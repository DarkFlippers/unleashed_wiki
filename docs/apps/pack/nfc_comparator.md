---
title: "NFC Comparator"
description: "A tool to check if a physical NFC card is the same as a saved digital one."
pack: extra
category: "NFC"
appid: "nfc_comparator"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Comparator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator"]
---
# NFC Comparator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_comparator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

A tool to check if a physical NFC card is the same as a saved digital one.

![NFC Comparator screenshot on Flipper Zero](/pack/screens/nfc_comparator.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/nfc_comparator.fap` |
| **Author** | acegoal07 |
| **Version** | `2.3` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/acegoal07/FlipperZero_NFC_Comparator" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → NFC Comparator` and choose `Compare Tools` or `Finder Tools`.
- Use `Select NFC Card` to pick a `.nfc` file from `/ext/nfc`, then run `Start Physical` (checks UID, UID length, protocol) or `Start Digital` (also compares NFC data).
- Use `Finder Tools` to locate matching saved `.nfc` files for a scanned physical card or find digital duplicates (including partial matches with matching UID and >80% data match).
- Open `Settings` to toggle `Recursive Search` (enabled by default) for scanning subfolders under `/ext/nfc`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/acegoal07/FlipperZero_NFC_Comparator)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator)
- [← All Pack Apps](/apps/pack/)
