---
title: "Sub Duplicate Finder"
description: "Identify and clean up duplicate .sub files in storage."
pack: extra
category: "Sub-GHz"
appid: "sub_dup_finder"
lastUpdated: false
original: ["https://github.com/Endika/flipper-sub-dup", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup"]
---
# Sub Duplicate Finder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sub_dup_finder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Identify and clean up duplicate .sub files in storage.

![Sub Duplicate Finder screenshot on Flipper Zero](/pack/screens/sub_dup_finder.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **Subfolder** | `Files` |
| **SD path** | `/ext/apps/Sub-GHz/Files/sub_dup_finder.fap` |
| **Author** | Endika |
| **Version** | `1.3.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/sub_dup_finder) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Endika/flipper-sub-dup" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Files → Sub Duplicate Finder`, pick `Folder:` (`..` goes up), and choose `[Use this folder]` (saved across launches, default `/ext/subghz`).
- Run `Find Duplicates` to scan `*.sub` files one level deep in the chosen folder (subfolders are not scanned; max 128 files per scan).
- Candidates match by CRC32 and size, then verify byte-for-byte before `Delete` removes the selected `.sub` file from the SD card.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Endika/flipper-sub-dup)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/sub_dup_finder)
- [← All Pack Apps](/apps/pack/)
