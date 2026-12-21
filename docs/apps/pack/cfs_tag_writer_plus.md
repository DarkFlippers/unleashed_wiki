---
title: "CFS Tag Writer+"
description: "Read, write & clone CFS filament spool NFC tags."
pack: extra
category: "NFC"
appid: "cfs_tag_writer_plus"
lastUpdated: false
original: ["https://github.com/BaniMun/cfs-tag-writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus"]
---
# CFS Tag Writer+

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/cfs_tag_writer_plus.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Read, write & clone CFS filament spool NFC tags.

![CFS Tag Writer+ screenshot on Flipper Zero](/pack/screens/cfs_tag_writer_plus.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/cfs_tag_writer_plus.fap` |
| **Author** | BaniMun |
| **Version** | `1.5` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/cfs_tag_writer_plus) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/BaniMun/cfs-tag-writer" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → CFS Tag Writer+` and hold a Creality CFS spool tag—or any writable generic `MIFARE Classic 1K` tag—to the Flipper back.
- Use `Reading tags` to inspect brand, material, color, weight, length, serial, UID, and the `Raw / Details` 48-byte ASCII+hex payload.
- Use `Writing tags` (`brand → material → color → weight`, with 240 named color shades), `Clone & Edit`, `Dual tag (x2)` (with swap prompt for both spool tags), or `Erasing`.
- Manage saved standard `.nfc` tags and templates under `Saved Tags` and `Template` in `/ext/apps_data/cfs_tag_writer_plus`.

## Pack notes

Read, write, clone and erase CFS filament spool NFC tags - brand/material/colour/weight picker, saved-tag library and reusable spool templates.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/BaniMun/cfs-tag-writer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/cfs_tag_writer_plus)
- [← All Pack Apps](/apps/pack/)
