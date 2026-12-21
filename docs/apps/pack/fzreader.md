---
title: "FZReader"
description: "Book reader for EPUB files."
pack: extra
category: "Tools"
appid: "fzreader"
lastUpdated: false
original: ["https://github.com/Leptopt1los/fzreader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader"]
---
# FZReader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fzreader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools</span>
</div>

Book reader for EPUB files.

![FZReader screenshot on Flipper Zero](/pack/screens/fzreader.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **SD path** | `/ext/apps/Tools/fzreader.fap` |
| **Author** | @leptopt1los |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/fzreader) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Leptopt1los/fzreader" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Place unencrypted `.epub` books on your SD card, then open `Apps → Tools → FZReader` and pick a book (supports Latin and Cyrillic scripts; no ZIP64, images, or table layout).
- Reading controls: `Left`/`Right` turns pages, hold `Up`/`Down` changes font size, `OK` opens book info & page jump, `Back` picks another book, and hold `Back` saves position and exits.
- On the info/jump screen, tap `Left`/`Right` to step 1 page or hold to accelerate (`1`→`2`→`4`→...→`64` pages), press `OK` to jump, `Back` to cancel, or hold `Back` to save and exit.
- Reading position and font size save to `/ext/apps_data/fzreader/state.txt` and auto-reopen the last book when its path and file size still match.

## Pack notes

EPUB book reader - Cyrillic and Latin, adjustable font size, chapter/page jump, saves and restores the reading position.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Leptopt1los/fzreader)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/fzreader)
- [← All Pack Apps](/apps/pack/)
