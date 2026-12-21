---
title: "IconEdit"
description: "Draw and edit 1-bit pixel art icons directly on the Flipper Zero and save them to the SD card."
pack: extra
category: "Tools"
appid: "iconedit"
lastUpdated: false
original: ["https://github.com/rdefeo/iconedit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit"]
---
# IconEdit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iconedit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools / Editors</span>
</div>

Draw and edit 1-bit pixel art icons directly on the Flipper Zero and save them to the SD card.

![IconEdit screenshot on Flipper Zero](/pack/screens/iconedit.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **Subfolder** | `Editors` |
| **SD path** | `/ext/apps/Tools/Editors/iconedit.fap` |
| **Author** | Roberto De Feo |
| **Version** | `0.7.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/iconedit) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/rdefeo/iconedit" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Editors → IconEdit` to create or edit static and animated 1-bit icons up to `128×64` (scrollable canvas when >32 px) using pixels, lines, circles, and rectangles.
- Manage animation frames (insert, duplicate, delete, frame rate) and preview playback with play/pause, zoom, and frame-by-frame stepping.
- Open `.png` or `.bmx` files and save as `.png`, multi-frame `.c`, `.bmx`, or `.xbm` under `/ext/apps_data/iconedit/` (animations export numbered `.png`/`.xbm` files in a subfolder).
- Send `.c` icon output directly to your PC over USB (or receive binary `.png`/`.bmx` via the repo's Python helper) without pulling the SD card.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/rdefeo/iconedit)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/iconedit)
- [← All Pack Apps](/apps/pack/)
