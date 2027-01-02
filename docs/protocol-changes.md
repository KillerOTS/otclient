# Zmiany protokołu w kliencie (gałąź `feature/protocol-1532`)

Każda zmiana jest ograniczona do `getClientVersion() >= 1532` (albo do wersji podanej przy zmianie), więc starsze wersje protokołu czytają pakiety jak wcześniej. Źródłem układu bajtów jest zawsze kod Canary z lokalnego repozytorium serwera; pliki i funkcje są podane przy każdej zmianie.

Stan testu w grze opisuje `testing-checklist.md`. Dopóki test nie ma wyniku „OK”, zmiana jest zbudowana, ale niepotwierdzona.

---

## 1. Lista potworów w bestiariuszu (`0xD6`)

- **Funkcja:** `ProtocolGame::parseBestiaryOverview`
- **Pliki:** `src/client/protocolgameparse.cpp`
- **Źródło:** Canary `BestiaryProtocol::addModernMonsterSearchEntry` (`src/server/network/protocol/bestiary_protocol.hpp`), użyte w `ProtocolGame::parseBestiarySendCreatures` dla `ReworkedMonsterCyclopediaPayload`; test `BestiaryProtocolTest.WritesNewProgressedModernEntry`.
- **Zmiana:** po u16 rasy czytany jest bajt „nowy wpis”; gdy postęp > 0, przed bajtem występowania czytany jest bajt trudności.
- **Przed zmianą:** każdy wpis czytany był o 1–2 bajty za krótko, więc lista potworów w klasie bestiariusza rozjeżdżała się od drugiej pozycji.
- **Test:** Cyclopedia → Bestiary → dowolna klasa (np. Construct z potworami Brasshaven); lista ma poprawne nazwy i postęp, log klienta bez błędów.

## 2. Dane potwora w bestiariuszu (`0xD7`)

- **Funkcja:** `ProtocolGame::parseBestiaryMonsterData`
- **Pliki:** `src/client/protocolgameparse.cpp`
- **Źródło:** Canary `ProtocolGame::parseBestiarysendMonsterData` (gałąź `usesReworkedPayload`).
- **Zmiana:** po u16 progu pełnego odblokowania czytany jest dodatkowy bajt (Canary wysyła zawsze 0); gwiazdki, występowanie i lista lootu są czytane tylko, gdy poziom odblokowania nie jest 0.
- **Przed zmianą:** otwarcie karty potwora czytało o bajt za mało (i całą sekcję lootu za dużo dla zablokowanych wpisów).
- **Test:** otwarcie karty zabitego i niezabitego potwora; liczby zabić, HP, exp i odporności zgadzają się z plikiem potwora.

## 3. Charms: lista ukończonych potworów (`0xD8`)

- **Funkcja:** `ProtocolGame::parseBestiaryCharmsData`
- **Pliki:** `src/client/protocolgameparse.cpp`
- **Źródło:** Canary `BestiaryProtocol::writeModernCharmMonsterEntries`, użyte w `ProtocolGame::sendBestiaryCharms`; testy `WritesSingleModernCharmMonsterWithoutAssignment`, `WritesMultipleModernCharmMonstersWithOptionalAssignment`.
- **Zmiana:** każdy wpis to u16 rasa, bajt „w pełni odblokowany”, bajt „ma przypisany charm” i, gdy ma, bajt id charmu. Wcześniej klient czytał u32 na rasę.
- **Test:** Cyclopedia → Charms; lista potworów do przypisania charmu zawiera tylko ukończone potwory i przypisanie charmu działa.

## 4. Cyclopedia postaci: statystyki obrony (`0xDA` typ `0x0E`)

- **Funkcja:** `ProtocolGame::parseCyclopediaCharacterInfo`, gałąź `CYCLOPEDIA_CHARACTERINFO_DEFENCESTATS`
- **Pliki:** `src/client/protocolgameparse.cpp`
- **Źródło:** Canary `ProtocolGame::sendCyclopediaCharacterDefenceStats` i `CyclopediaCombatStatsProtocol::Mitigation` (`cyclopedia_combat_stats_payload.hpp`).
- **Zmiana:** po umiejętności tarczy czytana jest jedna wartość u16 (nie dwie), a mitigacja to 5 wartości double: total, equipment, defence, shielding, wheel (nie 6).
- **Uwaga:** upstream OTClient czyta tu dwie u16 i 6 wartości. Nie wiadomo, który układ ma oficjalny klient 15.32; zmiana dopasowuje klienta do Canary, bo to z nim ma współpracować. Do potwierdzenia przy okazji porównania z oficjalnym klientem (patrz `missing-features.md`).
- **Przed zmianą:** odporności na żywioły w zakładce obrony były czytane 10 bajtów za daleko.
- **Test:** Cyclopedia → Character → Defence z założonym sprzętem z odpornościami; odporności zgadzają się z przedmiotami.

## 5. Market: kolejność opisów w szczegółach przedmiotu (`0xF8`)

- **Funkcja:** `readMarketDescriptions` (używana przez `ProtocolGame::parseMarketDetail`)
- **Pliki:** `src/client/protocolgameparse.cpp`
- **Źródło:** Canary `ProtocolGame::sendMarketDetail`: po klasie ulepszenia idą elemental bond, mantra, efekt imbuementu (od 15.10) i dopiero na końcu aktualny tier.
- **Zmiana:** od 15.10 opis „current tier” czytany jest jako ostatni. Liczba i rozmiary pól bez zmian, zmienia się tylko etykieta, pod którą trafia tekst.
- **Przed zmianą:** w szczegółach przedmiotu z tierem tekst elemental bond pokazywał się jako tier, mantra jako elemental bond itd.
- **Test:** Market → przedmiot z klasą ulepszenia (np. broń z tierem) → szczegóły; tier, mantra i elemental bond są pod właściwymi etykietami.

## 6. Podium potworów (`0xC2`)

- **Funkcja:** nowa `ProtocolGame::parseMonsterPodiumWindow`, nowy opcode `Proto::GameServerMonsterPodiumWindow = 194`
- **Pliki:** `src/client/protocolgameparse.cpp`, `src/client/protocolgame.h`, `src/client/protocolcodes.h`
- **Źródło:** Canary `ProtocolGame::sendMonsterPodiumWindow` i `ProtocolGame::sendPodiumDetails`.
- **Zmiana:** klient czyta cały pakiet i przekazuje dane do Lua jako `g_game.onMonsterPodiumWindow(lookType, lookTypeEx, selectedRaceId, isBossPodium, raceIds, position, itemId, stackPos, podiumVisible, monsterVisible, direction)`. Okna podium nie ma (to praca dla UI).
- **Przed zmianą:** opcode nieznany, klient porzucał resztę paczki.
- **Test:** użycie podium of tenacity/vigour; brak „Unhandled opcode 0xC2” w logu klienta i gra działa dalej.

## 7. Odsłonięcie gemu w Gem Atelier (`0xC5`)

- **Funkcja:** nowa `ProtocolGame::parseGemAtelierGemRevealed`, nowy alias `Proto::GameServerGemAtelierGemRevealed = 197`
- **Pliki:** `src/client/protocolgameparse.cpp`, `src/client/protocolgame.h`, `src/client/protocolcodes.h`
- **Źródło:** Canary `ProtocolGame::sendGemAtelierGemRevealed` (u16 indeks gemu) i `PlayerWheel::revealGem`, który zaraz po nim wysyła okno Wheel of Destiny.
- **Zmiana:** klient czyta u16 i wywołuje `g_game.onGemAtelierGemRevealed(gemIndex)`.
- **Przed zmianą:** po odsłonięciu gemu klient porzucał paczkę z oknem Wheel, więc nowy gem pokazywał się dopiero po ponownym otwarciu koła.
- **Test:** Wheel of Destiny → Gem Atelier → odsłoń gem; nowy gem od razu na liście, brak „Unhandled opcode 0xC5” w logu.

## Wcześniejsze zmiany (przed tą gałęzią, commit `1ae2257cc`)

- **Highscores (`0xB1` i zapytanie):** `ProtocolGame::sendHighscoreInfo` i `parseHighscores`; lista filtrów typu świata zgodna z Canary `HighscoresPayload::readFilters`/`writeFilters`. Test: okno Highscores pokazuje ranking.
- **Własne rasy potworów:** `g_things.addCustomRace` i `modules/gamelib/killerots_races.lua`; potwory Brasshaven (9001–9005) widoczne w Cyclopedii.
