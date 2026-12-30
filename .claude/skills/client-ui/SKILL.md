---
name: client-ui
description: Change how KillerOTS client windows look - layout, styles, HTML/CSS/OTUI templates, icons, button text in D:\KillerOTS\client (OTClient). Use before editing any .html, .css or .otui file there, or when a window is misaligned, overlapping, clipped or wrapping. Includes an offline preview that renders a window without logging in. Not for server code, protocol, C++ or module logic.
---

# KillerOTS client UI

## Rule 1: look before and after

Layouts edited blind broke the NPC trade window once and the forge twice. Never call a layout fixed
from reading the CSS. Preview it (Git Bash, about 10 s, does not touch the running client):

```
bash .claude/skills/client-ui/preview/preview.sh .claude/skills/client-ui/preview/cases/forge.lua <out-dir>
```

It runs a muted, off-screen copy of the client and writes `<out-dir>/user/*.png` plus a `DUMP` of real
widget rectangles. Read the PNGs, and compare rectangles with the user's screenshot.

- Run it on the unchanged files first, and confirm it reproduces the reported problem.
- **Open the window the way the game does**, then switch tabs and states (no cores, convergence). A tab built by `*if` after opening can lay out differently from one present at load. The forge opens on Conversion, and a preview that started on Fusion hid a clipped-button bug.
- For a new window, add a case in `preview/cases/`: load the module's html, set fake data, call `dumpTree(widget)` and `shoot(widget, 'name.png')`.
- A popup drawn over hidden windows leaves stale pixels behind in the shot. That is the harness, not the client: nothing repaints the area. `cases/threat.lua` shows how to preview a side-panel widget with fake server data.
- To try variants without touching the repo, edit the copy in `<out-dir>/modules` and pass `--no-sync` as the third argument.
- Keep scheduled callbacks in globals. The engine holds them weakly, and a local one dies with "expired lua function".
- The copy has no Tibia assets, so item and creature sprites are blank. Check those in the game.
- A window that needs live server data still needs a look in the game. Say what you did not check.

## This is not a browser

The engine is `src/framework/html/` and `src/framework/ui/uiwidgethtml.cpp`; flex is `uilayoutflexbox.cpp`.
Global defaults: `data/styles/html.css`, `data/styles/custom.css`. Examples: `docs/exampleHTML_flex/`.

- **Tags use OTUI styles.** `<button>` is the OTUI `Button` from `data/styles/10-buttons.otui`: padding 10, `text-offset: 0 2`, small `cipsoftFont`. Text sitting too low is that offset; reset it with `--text-offset: 0 0`.
- **Properties apply in alphabetical order**, and width/height add the padding known at that moment. So `height` on a button adds the OTUI 10+10, before your CSS `padding` applies, while `width` comes after `padding` and adds yours.
- **Negative heights are deliberate.** They subtract from that padding. Measured on a button: `height: -5px` gives 15 px, `height: 20px` gives 40 px, `width: 30px` gives 50 px. Do not "correct" them to positive values.
- **Flex shrinks everything**, even items with an explicit `width`. Text is then wrapped or painted over its neighbour. Give fixed items `flex-shrink: 0` and check that widths, padding and margins add up to the container.
- **A flex button with `*text` and no width collapses** to its padding (10 px in the forge). Give it a width.
- **Stretched height is not reliable** for items created later by `*if`: a button got 6 px instead of 20. Set `min-height` and `max-height`.
- **`overflow: scroll` adds a scrollbar as a sibling widget.** `*if` on the scrolling element leaves that bar behind, taking space in a flex row. Put `*if` on a wrapper around it.
- **Fonts:** text inside `<button>text</button>` is a child node with the default font. `*text="..."` draws on the button itself in `cipsoftFont`. Switching between them changes the look, so set `font` explicitly.
- **Match button width to its drawn frame.** With `--image-size: 107 21` the frame is 107 px wide, so a wider widget centres its text too far right.
- **"Smaller text" means the same typeface at a smaller size.** The user rejected a swap to the thinner `Verdana Bold-10px`. Bitmap fonts cannot shrink (`font-scale` breaks the letters); use `--ttf-font: verdana-bold; --ttf-font-size: 10;`, which matches `Verdana Bold-11px`.
- `--name: value` in CSS sets the OTUI property `name` (`--image-source`, `--text-offset`); it is not a CSS variable.
- `align-items: center` on a block parent centres the child vertically. An extra `margin-top` pushes it out of the frame.
- Files mix line endings. Keep each file's own, and check that `git diff --stat` is small.

## Bindings

- `{{expr}}` and `*attr="expr"` are re-evaluated every 50 ms, only while visible (`modules/modulelib/watchlist.lua`).
- A raw expression on screen, such as `self.fusion.improveButtonLabel`, means the value is nil or the binding failed. One failing binding also stops the ones after it.
- Usual cause: the HTML is newer than the running Lua. **HTML and CSS are re-read when a window is loaded again; Lua only on client restart.** After a change in both, ask for a full restart.

## OTUI windows

`Ctrl+Alt+U` opens the visual editor, `Ctrl+Alt+I` inspects any live widget. See `modules/dev_otui/README.md`.

## Working with the other thread

- This side owns layout, styles, templates, icons and texts. Server, protocol, C++ and module logic belong to the code thread. When a layout needs new data, ask for it.
- Both share this folder and the branch `killerots/protocol-1532`. Run `git status` and `git log -3` before editing, commit only your own files, and leave `init.lua`, `cache/`, `conf/` and `crashdump/` alone.
- The screen and the running client are shared with the user. Ask before taking them over. Escape in the game hides the user's side panels.
- UI text is English in the source; translations live in `data/locales`.
