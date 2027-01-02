# Brakujące funkcje i sprawy do decyzji

Stan na 2 stycznia 2027, gałąź `feature/protocol-1532`.

## Wymagają decyzji właściciela

### 1. Assets 15.32 (najważniejsze)

Klient ma appearances i sprite'y z 15.25 (ten sam plik w `data/things/1525` i `data/things/1532`), rozszerzone o własne przedmioty KillerOTS. Serwer ma appearances 15.32. W kliencie brakuje:

- 1409 obiektów (m.in. id od 52977 w górę),
- 37 outfitów (1922–1978),
- 1 efektu (343),
- 14 pocisków (69–82).

Tych rzeczy klient nie narysuje, nawet jeśli serwer je wyśle (np. przedmioty z 15.26–15.32 w lootcie lub w sklepie NPC). Potrzebne jest pobranie oficjalnych assets 15.32 i ponowne dołożenie do nich własnych sprite'ów KillerOTS (Obsidian coin, Brasshaven), bo nowe pliki nadpiszą obecny `appearances-aa44…dat`. To pobieranie plików z zewnątrz i zmiana pracy wątku grafiki, więc czeka na decyzję.

### 2. Aktualizacja serwera do upstream Canary

Serwer jest 62 commity za `opentibiabr/canary` `main`. Dla protokołu 15.32 liczą się #4317 (highscores), #4316 (Expert PvP) i #4261 (impact tracker; OTClienta nie dotyczy). Merge upstreamu to osobne zadanie z ryzykiem konfliktów z 52 lokalnymi commitami.

## Wymagają analizy (brak pewnego źródła)

- **Statystyki obrony w Cyclopedii:** upstream OTClient i Canary różnią się o jedną wartość u16 i jedną double. Klient jest dopasowany do Canary. Rozstrzygnąć może tylko porównanie z pakietem oficjalnego klienta 15.32.
- **Dodatkowy bajt w `0xD7` (dane potwora):** Canary wysyła zawsze 0 i nie opisuje, co oznacza. Klient go pomija.
- **Market w wersjach 15.00–15.09:** serwer wysyła tier po mantrze również tam; klient poprawiony tylko od 15.10 (nas dotyczy 15.32).

## Funkcje serwera bez odpowiednika w kliencie

| Funkcja | Pakiety | Co brakuje w kliencie |
|---|---|---|
| Podium potworów | `0xC2` (odczyt jest), akcja zapisu podium | Okno wyboru potwora/bossa i wysyłanie wyboru (UI) |
| Weapon proficiency: shaping | `0xB3` akcje 4–8, `0xBB` | Okno kształtowania perków z 15.30 (UI + wysyłanie akcji) |
| Wyszukiwarka depozytu | `0x94`, `0x99`, `0x9A` | Całość: zapytanie, lista wyników, szczegóły |
| Team Finder | `0x2C`, `0x2D` i zapytania | Całość |
| Cyclopedia: mapa (discovery/donation) | `0xDB`/`0xDD` w układzie 15.32 | Nie sprawdzone w tym audycie |
| Gem Atelier: reakcja na odsłonięcie | `0xC5` | Klient odczytuje pakiet; ewentualne podświetlenie nowego gemu to UI |

## Nie sprawdzone pole po polu w tym audycie

Logowanie, mapa, ruch, statystyki postaci (`0xA0`, `0xA1`), kontenery, walka, loot, NPC, Forge, Wheel of Destiny, sklep, prey, imbuementy i domy działały w grze w poprzednich sesjach, ale w tym audycie nie były porównywane bajt po bajcie. Nie są oznaczone jako zgodne.
