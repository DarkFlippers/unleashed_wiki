---
title: "FlipNote"
description: "A real text editor for Flipper Zero. Open, edit and save files directly on device."
pack: base
category: "Tools"
appid: "flipnote"
lastUpdated: false
original: ["https://github.com/morty517/flipnote", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote"]
---
# FlipNote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipnote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Tools / Editors</span>
</div>

A real text editor for Flipper Zero. Open, edit and save files directly on device.

![FlipNote screenshot on Flipper Zero](/pack/screens/flipnote.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Tools |
| **Subfolder** | `Editors` |
| **SD path** | `/ext/apps/Tools/Editors/flipnote.fap` |
| **Author** | morty517 |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/flipnote) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/morty517/flipnote" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Editors → FlipNote`; streams large SD card files via a ~80-line virtual buffer with toggleable row numbers and 8 zoom levels (`0.25×`–`2.00×`).
- Editor: `Up`/`Down` moves lines, `Left`/`Right` scrolls horizontally, short `OK` adds a blank line, long `OK` edits (`: " / \ | ? *` symbols), short `Back` opens menu, long `Back` exits.
- Menu: `Left`/`Right` switches `F` (File), `E` (Edit), and `V` (View) tabs, `Up`/`Down` selects, `OK` runs, and `Back` closes.
- Use `Save As` with a full path (e.g. `/ext/notes/todo.txt`) or filename, and `E` for `Find` (`Up`/`Down` jumps matches, `Back` exits), `Find+Replace`, `Copy Line`, `Paste Line`, `Delete row`, and `Goto Row`.

## Pack notes

+ added custom keyboard with extra symbols.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/morty517/flipnote)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipnote)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipnote)
- [← All Pack Apps](/apps/pack/)
