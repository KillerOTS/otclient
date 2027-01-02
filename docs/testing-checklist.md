# Lista testów protokołu 15.32

Każdy test wykonujemy osobno, na zbudowanym kliencie z gałęzi `feature/protocol-1532` i lokalnym serwerze Canary. Po każdym teście sprawdzamy:

- log klienta `otclient.log`: brak `Unhandled opcode`, brak wyjątków parsera,
- log serwera `canary-run.log`: brak błędów `NetworkMessage` i ostrzeżeń dla tego pakietu.

Wynik: **OK** (działa i logi czyste), **BŁĄD** (opis), **—** (jeszcze nie testowane). Funkcja bez wyniku OK nie jest uznana za działającą.

## Build

| Krok | Sposób | Wynik |
|---|---|---|
| Kompilacja klienta | `build-client.cmd`, 2.01.2027 | OK (`BUILD_OK`) |

## Zmiany z tej gałęzi

| # | Funkcja | Jak testować | Wynik |
|---|---|---|---|
| 1 | Bestiariusz: lista potworów (`0xD6`) | Cyclopedia → Bestiary → klasa Construct i jedna klasa z oficjalnymi potworami. Nazwy, liczby zabić i postęp muszą się zgadzać. | — |
| 2 | Bestiariusz: dane potwora (`0xD7`) | Karta potwora zabitego (np. Cogcrawler) i niezabitego. HP, exp, prędkość, pancerz i odporności zgodne z plikiem potwora. | — |
| 3 | Charms (`0xD8`) | Cyclopedia → Charms. Lista potworów do przypisania, przypisanie i zdjęcie charmu. | — |
| 4 | Cyclopedia: obrona (`0x0E`) | Cyclopedia → Character → Defence w zbroi z odpornościami. Odporności zgodne ze sprzętem. | — |
| 5 | Market: szczegóły (`0xF8`) | Market → broń z tierem → szczegóły. Tier, mantra i elemental bond pod właściwymi etykietami. | — |
| 6 | Podium (`0xC2`) | Użyć podium of tenacity lub vigour. Brak `Unhandled opcode 0xC2`, gra działa dalej. | — |
| 7 | Gem Atelier (`0xC5`) | Wheel → Gem Atelier → odsłonić gem. Nowy gem od razu widoczny, brak `Unhandled opcode 0xC5`. | — |
| 8 | Highscores (`0xB1`) | Okno Highscores: ranking, zmiana kategorii, „own rank”. | — |
| 9 | Własne rasy (Cyclopedia) | Potwory Brasshaven widoczne z nazwą i wyglądem w bestiariuszu. | — |

## Systemy z listy zadania (regresja)

| System | Jak testować | Wynik |
|---|---|---|
| Logowanie | Lista postaci, wejście do gry, ponowne wejście po wylogowaniu | — |
| Mapa i ruch | Chodzenie, zmiana piętra, teleport | — |
| Statystyki | HP, mana, cap, skille, exp po zabiciu potwora | — |
| Ekwipunek i kontenery | Zakładanie przedmiotów, otwieranie plecaków, przenoszenie stosów | — |
| Potwory i walka | Atak, czary, obrażenia i leczenie na ekranie | — |
| Loot | Otwarcie zwłok, autoloot do loot pouch | — |
| NPC | Handel (kup/sprzedaj), rozmowa | — |
| Market | Wejście, przeglądanie, wystawienie i anulowanie oferty | — |
| Bosstiary | Lista bossów, sloty bossów | — |
| Wheel of Destiny | Otwarcie, rozdanie punktów, zapis | — |
| Exaltation Forge | Fusion, transfer, historia | — |
| Quest log | Lista questów, misje, tracker | — |
| Sklep | Otwarcie, wyszukiwanie, zakup | — |
| Prey | Okno prey, reroll | — |
| Imbuementy | Nałożenie imbuementu ze zwoju | — |
