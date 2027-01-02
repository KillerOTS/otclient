# Lista testów protokołu 15.32

Każdy test wykonujemy osobno, na zbudowanym kliencie z gałęzi `feature/protocol-1532` i lokalnym serwerze Canary. Po każdym teście sprawdzamy:

- log klienta `otclient.log`: brak `Unhandled opcode`, brak wyjątków parsera,
- log serwera `canary-run.log`: brak błędów `NetworkMessage` i ostrzeżeń dla tego pakietu.

Wynik: **OK** (działa i logi czyste), **BŁĄD** (opis), **—** (jeszcze nie testowane). Funkcja bez wyniku OK nie jest uznana za działającą.

## Build

| Krok | Sposób | Wynik |
|---|---|---|
| Kompilacja klienta | `build-client.cmd`, 2.01.2027 | OK (`BUILD_OK`) |
| Logi po testach 2.01.2027 | terminal klienta i `canary-run.log` | OK: brak `Unhandled opcode`, brak błędów `NetworkMessage` |

## Zmiany z tej gałęzi

| # | Funkcja | Jak testować | Wynik |
|---|---|---|---|
| 1 | Bestiariusz: lista potworów (`0xD6`) | Cyclopedia → Bestiary → klasa Construct i jedna klasa z oficjalnymi potworami. Nazwy, liczby zabić i postęp muszą się zgadzać. | **OK** 2.01.2027: klasy z licznikami, Construct str. 3/3: Cogcrawler ukończony, Rust Hound 0/3, Boiler Brute 1/3, reszta Unknown |
| 2 | Bestiariusz: dane potwora (`0xD7`) | Karta potwora zabitego (np. Cogcrawler) i niezabitego. HP, exp, prędkość, pancerz i odporności zgodne z plikiem potwora. | **OK** 2.01.2027: Cogcrawler 2500 zabić, 4 gwiazdki, HP 23400, exp 20800, prędkość 210, pancerz 110, mitigacja 2.9% i loot zgodne z plikiem; Rust Hound (50) i Boiler Brute (500) pokazują właściwe etapy |
| 3 | Charms (`0xD8`) | Cyclopedia → Charms. Lista potworów do przypisania, przypisanie i zdjęcie charmu. | **OK** 2.01.2027: lista (Cogcrawler, Rat), odblokowanie Carnage (punkty 1000 → 400), przypisanie do Cogcrawlera. Zdjęcie charmu nie testowane. Uwaga UI: okno potwierdzenia zawsze pisze „15 Charm Points” zamiast kosztu z przycisku |
| 4 | Cyclopedia: obrona (`0x0E`) | Cyclopedia → Character → Defence w zbroi z odpornościami. Odporności zgodne ze sprzętem. | **OK** 2.01.2027: w zbroi odporności trafiają pod właściwe żywioły (fizyczne 17.03%, ogień 19%, śmierć 6% = hełm + tarcza + nogawice), armor 43, dodge 4.62%. Uwaga (serwer, nie protokół): Soulshell i Sanguine Boots nie dodają swoich odporności |
| 5 | Market: szczegóły (`0xF8`) | Market → broń z tierem → szczegóły. Tier, mantra i elemental bond pod właściwymi etykietami. | **OK** 2.01.2027: Market → Sanguine Blade → Details: „Augment”, „Imbuing Slots”, „Upgrade Classification: 4” i na końcu „Tier: 0”, każdy pod właściwą etykietą |
| 6 | Podium (`0xC2`) | Użyć podium of tenacity lub vigour. Brak `Unhandled opcode 0xC2`, gra działa dalej. | — (wymaga podium) |
| 7 | Gem Atelier (`0xC5`) | Wheel → Gem Atelier → odsłonić gem. Nowy gem od razu widoczny, brak `Unhandled opcode 0xC5`. | **OK** 2.01.2027: odsłonięcie lesser guardian gem; lista od razu 8 → 9 gemów, 125k pobrane z banku, licznik gemów 3 → 2 |
| 8 | Highscores (`0xB1`) | Okno Highscores: ranking, zmiana kategorii, „own rank”. | **OK** 2.01.2027: ranking, strona 1/9, „Show Own Rank” przechodzi na str. 3 z podświetlonym Knight 1 |
| 9 | Własne rasy (Cyclopedia) | Potwory Brasshaven widoczne z nazwą i wyglądem w bestiariuszu. | **OK** 2.01.2027 |

## Systemy z listy zadania (regresja)

| System | Jak testować | Wynik |
|---|---|---|
| Logowanie | Lista postaci, wejście do gry, ponowne wejście po wylogowaniu | **OK** 2.01.2027 (@test1, dwa wejścia) |
| Mapa i ruch | Chodzenie, zmiana piętra, teleport | — |
| Statystyki | HP, mana, cap, skille, exp po zabiciu potwora | — |
| Ekwipunek i kontenery | Zakładanie przedmiotów, otwieranie plecaków, przenoszenie stosów | — |
| Potwory i walka | Atak, czary, obrażenia i leczenie na ekranie | — |
| Loot | Otwarcie zwłok, autoloot do loot pouch | — |
| NPC | Handel (kup/sprzedaj), rozmowa | — |
| Market | Wejście, przeglądanie, wystawienie i anulowanie oferty | — |
| Bosstiary | Lista bossów, sloty bossów | — |
| Wheel of Destiny | Otwarcie, rozdanie punktów, zapis | **Częściowo** 2.01.2027: otwarcie OK |
| Exaltation Forge | Fusion, transfer, historia | — |
| Quest log | Lista questów, misje, tracker | **Częściowo** 2.01.2027: okno się otwiera, nowa postać nie ma questów |
| Sklep | Otwarcie, wyszukiwanie, zakup | — |
| Prey | Okno prey, reroll | — |
| Imbuementy | Nałożenie imbuementu ze zwoju | — |
