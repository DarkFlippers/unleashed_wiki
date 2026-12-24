---
title: "Text processor"
description: "Create, view, and edit files up to 2 GB directly on Flipper Zero as UTF-8 text (Latin and Cyrillic) or HEX, with a built-in on-screen keyboard."
pack: base
category: "Tools"
appid: "text_processor"
lastUpdated: false
original: ["https://github.com/Rodov/FlipperZero-Text_Processor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor"]
---
# Text processor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/text_processor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Tools / Editors</span>
</div>

Create, view, and edit files up to 2 GB directly on Flipper Zero as UTF-8 text (Latin and Cyrillic) or HEX, with a built-in on-screen keyboard.

![Text processor screenshot on Flipper Zero](/pack/screens/text_processor.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Tools |
| **Subfolder** | `Editors` |
| **SD path** | `/ext/apps/Tools/Editors/text_processor.fap` |
| **Author** | @Fortunate |
| **Version** | `2.5` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Rodov/FlipperZero-Text_Processor" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Editors → Text processor`: on the start screen, press `Left` for help, `OK` to open an existing file, or `Right` to create a new file (the file browser remembers your last folder across launches).
- New file: browse to a folder (`Up`/`Down` select, `Right` enter, `Left` up one level), press `OK`, type the name (`.txt` is pre-filled after the cursor; press `DEL` to change the extension), and press `OK` on the keyboard.
- View & Edit: `Up`/`Down` moves by line, `Left`/`Right` jumps pages (hold to speed up), `OK` enters Edit / typing, `Back` steps back, hold `OK` toggles Text and HEX modes, and hold `Back` exits with a save/discard prompt.
- Typing: press `OK` for lowercase or hold `OK` for uppercase; `DEL` deletes after the cursor (hold to delete before); the top-right key cycles `ABC` (English), `123` (digits/symbols), and `АБВ` (Russian). In HEX, `Up`/`Down` changes a digit, `Left`/`Right` selects it, and `++` at EOF appends a byte.
- Limits: reads files up to `2 GB` in chunks; up to `8 KB` of new text between saves; Cyrillic is supported in UTF-8 content (not in new filenames); resizing a file needs free SD space equal to at least the file size.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Rodov/FlipperZero-Text_Processor)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor)
- [← All Pack Apps](/apps/pack/)
