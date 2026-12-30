# Brasshaven monsters

Five original creatures that replace the golems of the Brasshaven hunting ground. The sprites are rendered by the
scripts in `source/` (3D shapes turned into 64x64 pixel art); no Tibia sprite is reused. `preview.gif` shows them all.

| Folder | Monster | Lua draft | Replaces (spawns) | HP / exp |
| --- | --- | --- | --- | --- |
| `cogcrawler` | Cogcrawler | `cogcrawler.lua` | Damaged Worker Golem 9, Golden Servant 6, Iron Servant 3 | 380 / 230 |
| `rusthound` | Rust Hound | `rust_hound.lua` | Worker Golem 12, Rustheap Golem 12 | 2150 / 1680 |
| `boilerbrute` | Boiler Brute | `boiler_brute.lua` | Glooth Golem 19, Walker 12 | 2850 / 1840 |
| `sentinel` | Galvanic Sentinel | `galvanic_sentinel.lua` | Metal Gargoyle 15 | 2050 / 1300 |
| `colossus` | Forge Colossus | `forge_colossus.lua` | War Golem 19 | 4400 / 2350 |

HP and experience are close to the spawn-weighted average of the replaced monsters, so the hunting ground keeps its level.

## Sprites

64x64 RGBA PNG, transparent background, no colour mask layer (outfit colours do not apply).

- `walk_<dir>_<phase>.png`: 8 phases. `idle_<dir>_<phase>.png`: 4 phases. `corpse.png`: one item sprite.
- `<dir>`: 0 north, 1 east, 2 south, 3 west, the pattern_width order of the appearances file.
- Sprite order in a frame group: phase 0 dir 0-3, phase 1 dir 0-3, and so on.

Appearance, modelled on outfit 605 (Walker):

- Frame group 0 (idle): pattern 4x1x1, 1 layer, 4 phases, 300 ms each. Existing constructs have a still idle, so one phase
  is a safe fallback: use `idle_<dir>_0.png`.
- Frame group 1 (moving): pattern 4x1x1, 1 layer, 8 phases, 300 ms each, loop type infinite (0).
- `bounding_square` and `bounding_box_per_direction` come from the PNG alpha.

Corpses: copy the flags of item 20972 (dead glooth golem) and put `corpse.png` in as a 64x64 sprite.

## Suggested ids

The drafts use outfits 3001-3005 (highest used in 1532: 1949) and corpse items 60001-60005 (60000 is the obsidian coin),
in table order. Nothing is registered yet; change them in the Lua drafts if they clash.

## Skills

All spells already exist on the server.

- Cogcrawler: melee, thrown stone, small energy burst; speeds up. Weak to energy.
- Rust Hound: fast; bite that bleeds, short fire breath. Slightly weak to energy and ice.
- Boiler Brute: fire cone, burst of hot steam around it, `walker skill reducer`; heals. Weak to ice.
- Galvanic Sentinel: keeps 4 squares away; energy bolt, energy ball, `energy chain`, `war golem electrify`. Weak to earth and physical.
- Forge Colossus: hard melee, ground slam, fireball, `war golem skill reducer`; heals. Weak to ice.

## Open points

- The drafts have no Bestiary entry. The client reads race data from its static data file, so new races need work there too.
- Item ids, spell names and constants were checked against the server files. The drafts were not loaded in a running server,
  and the balance was not tested.

## Rebuild

In an empty folder with the files from `source/`: `python run.py full`, then `python wrecks.py` (Python, numpy, Pillow). Output goes to `fr/`.
