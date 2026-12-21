---
title: "Barcode App"
description: "App allows you to display various barcodes on flipper screen."
pack: base
category: "Tools"
appid: "barcode_app"
lastUpdated: false
original: ["https://github.com/Kingal1337/flipper-barcode-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen"]
---
# Barcode App

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/barcode_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Tools</span>
</div>

App allows you to display various barcodes on flipper screen.

![Barcode App screenshot on Flipper Zero](/pack/screens/barcode_app.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Tools |
| **SD path** | `/ext/apps/Tools/barcode_app.fap` |
| **Author** | @Kingal1337, AzureSky |
| **Version** | `2.1` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/barcode_app) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Kingal1337/flipper-barcode-generator" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Barcode App` and choose `Create Barcode` (`Left`/`Right` selects format), `Load Barcode`, or `Edit Barcode` (scroll to the bottom of the edit form to delete).
- Supports `UPC-A` (11/12 digits), `EAN-8` (7/8), `EAN-13` (12/13), `Code 39`, `Codabar`, `Code 128` (Set B), `Code 128C`, and Version 1 `QR Code` (up to 41 digits, 25 alphanumeric, or 17 ASCII chars).
- Data keyboards restrict keys to valid format characters; UPC/EAN auto-calculate check digits when given the shorter length, Code 128C auto-pads odd counts, and spaces/hyphens are ignored.
- Saved `.txt` entries live in `/ext/apps_data/barcodes`; check `Error Codes Info` if validation fails.

## Detailed guide

- [Read the full wiki guide for this app](/apps/barcode)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Kingal1337/flipper-barcode-generator)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/barcode_app)
- [← All Pack Apps](/apps/pack/)
