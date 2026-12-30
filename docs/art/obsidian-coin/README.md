# Obsidian coin

Recoloured crystal coin (item 3043). **Chosen by the user on 2026-12-30: variant C.** A, B and D are kept for later use.

| Folder | Look |
| --- | --- |
| `A` | black, violet sheen |
| `B` | black, violet outline |
| `C` | dark violet (chosen) |
| `D` | black, orange sheen |

Each folder holds 32x32 RGBA PNGs with a transparent background, in the sprite order of item 3043 (pattern 4x2):
`0` = 1 coin, `1` = 2, `2` = 3, `3` = 4, `4` = 5+, `5` = 10+, `6` = 25+, `7` = 50+.

`preview.png` compares all variants with the existing coins. `source/` has the scripts that made them:
run `extract.py`, then `make.py`, in an empty folder (Python with Pillow).
