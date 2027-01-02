# Audyt protokołu: OTClient Redemption ↔ Canary 15.32

Data audytu: 2 stycznia 2027. Gałąź klienta: `feature/protocol-1532`.

## 1. Stan repozytoriów

| Repozytorium | Gałąź lokalna | Commit lokalny | Baza wspólna z upstreamem | Różnica do upstream `main` |
|---|---|---|---|---|
| OTClient (KillerOTS/otclient) | `feature/protocol-1532` (z `killerots/protocol-1532`) | `1ae2257cc` | `c689da87c` z 11.12.2026 (opentibiabr/otclient #1870) | 32 commity przed upstreamem, 2 za nim (tylko literówki w tooltipach: #1871, #1873) |
| Canary (KillerOTS/canary-server) | `claude/project-thread-bsamtr` | `6070ded17` | `44ff0d77f` z 30.12.2026 (opentibiabr/canary #4256) | 52 commity przed upstreamem, 62 za nim |

Upstream Canary ma od tego czasu trzy poprawki protokołu 15.32, których lokalny serwer jeszcze nie ma:

- `935feda52` (#4317): serwer przyjmuje BattlEye `0xFF` w zapytaniu o highscores oficjalnego klienta i poprawia numery nagłówka kolumny wartości.
- `d4b914d04` (#4316): tryb Expert PvP dla klienta 15.32 (bajt w `0xA0` i w pakiecie logowania).
- `4d36e96e6` (#4261): `0xCC` impact tracker wysyła oficjalnemu klientowi 15.32 dwie wartości obrażeń. OTClient dalej dostaje starą postać pakietu, więc ten commit nie zmienia niczego dla naszego klienta.

## 2. Rzeczywista wersja protokołu

- Klient loguje się jako 15.32 (`Protocol: 1532` w logu serwera).
- Serwer przypisuje mu profil `current` (`Profile: current`), czyli ten sam zestaw cech co oficjalnemu klientowi 15.32: `CurrentPayload`, `ReworkedMonsterCyclopediaPayload`, `ExtendedCreatureIconPayload`, `WeaponProficiencyShapingPayload`, `CompactExaltationBaseData`, `SpellDataModificationPayload`, `ObjectInformationPayload` i inne (pełna lista: `src/server/network/protocol/protocol_profile.cpp`, `currentProfile`).
- Odstępstwa tylko dla OTClienta serwer robi w kilku miejscach przez `isOTC`: brak `eventBonus` przy szansie na trafienie krytyczne w Cyclopedii, stała postać akcji charmów (`readCharmAction(msg, true)`), stara postać `0xCC`.
- Klient ma kod 15.32 od commitu `4e934e0d1` (87 linii w parserze), dopisywany później tam, gdzie coś psuło się w grze. Ten audyt sprawdza resztę pakietów, które zmienił commit Canary `b93fb7c8a` („update client support to 15.32”, #4220).

## 3. Metoda

1. Automatyczne porównanie opcode'ów: pierwszy bajt każdej wiadomości budowanej w `ProtocolGame::send*` serwera (129 opcode'ów) zestawiony z gałęziami `case Proto::...` w `ProtocolGame::parseMessage` klienta (183 obsługiwane). W drugą stronę: opcode'y wysyłane przez `protocolgamesend.cpp` klienta (133) zestawione z `parsePacket` serwera i modułami Lua `recvbyte` (`data/modules/modules.xml`).
2. Ręczne porównanie pole po polu (typ i kolejność) dla pakietów, które zmienił commit `b93fb7c8a`, oraz dla systemów z listy zadania. Źródłem prawdy jest kod serwera i jego testy jednostkowe (`tests/unit/server/network/protocol/*_test.cpp`), nie zgadywanie.
3. Porównanie `appearances.proto` klienta i serwera oraz identyfikatorów w `appearances.dat` obu stron.

## 4. Opcode'y serwer → klient, których klient nie obsługuje

| Opcode | Funkcja serwera | Czy serwer może go wysłać do naszego klienta | Skutek | Stan |
|---|---|---|---|---|
| `0xC5` | `sendGemAtelierGemRevealed` | Tak, po odsłonięciu gemu w Gem Atelier (profil `current`) | Klient kończył czytanie całej paczki na nieznanym opcodzie, więc gubił też wysłane zaraz po nim okno Wheel of Destiny | Poprawione |
| `0xC2` | `sendMonsterPodiumWindow` | Tak, przy użyciu podium (tenacity/vigour) | Jak wyżej: utrata reszty paczki | Poprawione (parser bez okna, dane idą do Lua `g_game.onMonsterPodiumWindow`) |
| `0x99` | `sendDepotSearchResultDetail` | Nie: klient nie ma wyszukiwarki depozytu i nigdy nie wysyła zapytania | Brak | Brakująca funkcja (wyszukiwarka depozytu) |
| `0x2C`, `0x2D` | `sendLeaderTeamFinder`, `sendTeamFinderList` | Nie: klient nie ma Team Findera | Brak | Brakująca funkcja |
| `0xF7` | `sendMarketLeave` | Nie: `Player::sendMarketLeave` nie jest nigdzie wywoływane | Brak | Bez zmian |
| `0x80` | `sendCharacterAuctionProbe` | Nie: brak wywołań | Brak | Bez zmian |

## 5. Opcode'y klient → serwer bez obsługi po stronie serwera

| Opcode | Funkcja klienta | Uwagi |
|---|---|---|
| `0x33` | `ClientChangeMapAwareRange` | Rozszerzenie OTClienta; Canary go nie obsługuje i klient wysyła go tylko z włączoną cechą |
| `0x9B`, `0xF2` | zgłoszenia naruszeń zasad | Wyłączone w Canary (zakomentowane `case 0xF2`) |
| `0xED` | `ClientPreyRequest` | W Canary `0xED` to zapytanie o saldo zasobów; obsługiwane jako `ResourceBalance` |
| `0xF3` | `ClientRequestItemInfo` | Stary pakiet; w 15.32 obsługa informacji o przedmiocie idzie przez `ObjectInformationPayload` |
| `0x0F`, `0xD0`, `0xD8`–`0xDA`, `0xEF` | | Obsługiwane przez moduły Lua serwera (`recvbyte`), więc działają |

## 6. Porównanie struktur pakietów (pole po polu)

Legenda: **Zgodny**: typy i kolejność pól zgadzają się dla profilu `current`. **Poprawiony**: była niezgodność, jest poprawka na tej gałęzi. **Niesprawdzony**: nie porównany w tym audycie.

| System | Pakiety | Wynik |
|---|---|---|
| Stworzenia | `0x61/0x62` (AddCreature), `0x8B` typ 14/15 (ikony), znaczniki | Zgodny |
| Saldo zasobów | `0xEE` (szerokości u32/u64 dla każdego typu) | Zgodny |
| Ekwipunek (liczniki) | `0xF5` (liczniki kodowane zmienną długością) | Zgodny |
| Informacja o obiekcie | odpowiedź `ObjectInformationPayload` | Zgodny |
| Modyfikacje czarów | `0x60` | Zgodny |
| Bestiariusz: lista potworów | `0xD6` | **Poprawiony**: 15.32 dodaje bajt „nowy wpis” i bajt trudności przed występowaniem |
| Bestiariusz: dane potwora | `0xD7` | **Poprawiony**: 15.32 dodaje bajt po progach odblokowania i pomija gwiazdki, występowanie i loot dla wpisu zablokowanego |
| Charms | `0xD8` | **Poprawiony**: lista ukończonych potworów w 15.32 to u16 rasa + bajt „w pełni odblokowany” + bajt „ma charm” + opcjonalny id charmu (klient czytał u32 na rasę) |
| Bestiariusz: rasy, zmiana wpisu, tracker | `0xD5`, `0xD9`, `0xB9` | Zgodny |
| Bosstiary | `0x73`, `0x62` (sloty), `0x61` (progi) | Zgodny |
| Cyclopedia postaci | ogólne, podstawowe, atak (`0x0D`), różne (`0x0F`) | Zgodny |
| Cyclopedia postaci: obrona | `0xDA` typ `0x0E` | **Poprawiony**: serwer wysyła jedną wartość u16 po umiejętności tarczy i 5 wartości mitigacji; klient czytał dwie u16 i 6 wartości, przesuwając odporności |
| Market | `0xF6`, `0xF8`, `0xF9` (wszystkie warianty) | Układ bajtów zgodny; **Poprawiony** opis szczegółów: serwer wysyła „current tier” jako ostatni opis, klient przypisywał go do innej etykiety |
| Highscores | `0xB1` i zapytanie | **Poprawiony** wcześniej (commit `1ae2257cc`): lista filtrów typu świata |
| Quest log i tracker | `0xF0`, `0xF1`, `0xD0` (z Lua serwera) | Zgodny |
| Dźwięki, efekty, news, błędy, koniec sesji | `0x83`, `0x85`, `0x98`, `0xED`, `0x18` | Zgodny |
| Weapon proficiency | `0x5C`, `0xC4`, akcje `0xB3` | Zgodny; klient pomija perki „shaping” (brak okna), `0xBB` (oferty reshape) serwer wysyła tylko po akcji, której klient nie ma |
| Logowanie, mapa, ruch, statystyki, kontenery, walka, loot, NPC, Forge, Wheel, sklep, prey, imbuementy, domy | | Sprawdzone w grze w poprzednich sesjach (działały); w tym audycie nie porównywane pole po polu, więc formalnie **Niesprawdzony** |

## 7. Protobuf i assets

- `appearances.proto` klienta jest nadzbiorem pól serwera. Różnice (`string` ↔ `bytes`, inne tagi `HOOK_TYPE`, brak `reward_chest_id` w kliencie) nie psują odczytu, bo protobuf pomija nieznane pola, a `string` i `bytes` mają ten sam zapis.
- `staticdata` używa tylko klient (Cyclopedia). Własne potwory KillerOTS nie są w oficjalnym `staticdata`, dlatego od commitu `1ae2257cc` klient dopisuje je w `modules/gamelib/killerots_races.lua` (`g_things.addCustomRace`).
- **Assets są z 15.25, nie z 15.32.** `data/things/1532` i `data/things/1525` zawierają ten sam `appearances-aa44…dat` (zmodyfikowany lokalnie o własne przedmioty KillerOTS). W `data/items/appearances.dat` serwera jest o 1409 obiektów, 37 outfitów, 1 efekt i 14 pocisków więcej (np. obiekty od id 52977, outfity 1922–1978, pociski 69–82). Klient nie narysuje tych rzeczy. W drugą stronę nie brakuje niczego: każdy id z klienta jest na serwerze.

## 8. Podsumowanie

Sześć niezgodności, które psuły okna lub gubiły pakiety, jest poprawionych w kliencie (szczegóły w `protocol-changes.md`). Brakujące funkcje i assets opisuje `missing-features.md`. Co zostało przetestowane i jak, opisuje `testing-checklist.md`.
