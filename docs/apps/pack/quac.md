---
title: "Quac!"
description: "Quick-action universal remote: organize and fire Sub-GHz, Infrared, NFC, RFID, and playlist actions from one menu."
pack: base
category: "Tools"
appid: "quac"
lastUpdated: false
original: ["https://github.com/rdefeo/quac", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac"]
---
# Quac!

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/quac.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Tools</span>
</div>

Quick-action universal remote: organize and fire Sub-GHz, Infrared, NFC, RFID, and playlist actions from one menu.

![Quac! screenshot on Flipper Zero](/pack/screens/quac.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Tools |
| **SD path** | `/ext/apps/Tools/quac.fap` |
| **Author** | Roberto De Feo |
| **Version** | `0.10.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/quac) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/rdefeo/quac" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Record signals first in native Flipper apps, then open `Apps → Tools → Quac!` to launch `.sub`, `.ir`, `.nfc`, `.rfid`, `.ibtn`, `.picopass`, and playlist files from one menu.
- Press `OK` to open a folder or play a signal (blue LED flashes during transmit), `Up`/`Down` to navigate, and `Back` to go up a folder.
- Hold `Right` on an item for `* IMPORT ALL *`, `Import Here`, `Import Link Here`, `Create Group`, `Rename`, or `Delete`.
- Default emulation durations (`RFID` 2.5 s; `NFC`/`iButton`/`Picopass` 1 s) and layout options are configurable in `Settings`; rolling-code `.sub` files auto-resave counter state after playback.

## Pack notes

Various fixes by @WillyJL, Last SubGHz and Link file Fixes by @xMasterX, and first subghz fixes by Dmitry.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/rdefeo/quac)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/quac)
- [← All Pack Apps](/apps/pack/)
