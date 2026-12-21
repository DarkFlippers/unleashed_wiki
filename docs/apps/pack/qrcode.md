---
title: "QR Code"
description: "Generate and display QR codes on the Flipper Zero screen from saved text files on the SD card."
pack: extra
category: "Tools"
appid: "qrcode"
lastUpdated: false
original: ["https://github.com/bmatcuk/flipperzero-qrcode", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode"]
---
# QR Code

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/qrcode.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools</span>
</div>

Generate and display QR codes on the Flipper Zero screen from saved text files on the SD card.

![QR Code screenshot on Flipper Zero](/pack/screens/qrcode.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **SD path** | `/ext/apps/Tools/qrcode.fap` |
| **Author** | Bob Matcuk |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/qrcode) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/bmatcuk/flipperzero-qrcode" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Create `.qrcode` text files in `/ext/qrcodes` using `Filetype: QRCode`, `Version: 0` (faster), and `Message: <text>`.
- For multi-line text or manual encoding, use `Version: 1` with multiple `Message:` lines and optional `QRMode` (`N` numeric, etc.), `QRVersion`, and `QRECC` in that order (auto-selected if omitted).
- Open `Apps → Tools → QR Code` and pick a `.qrcode` file to display it on screen.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/bmatcuk/flipperzero-qrcode)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/qrcode)
- [← All Pack Apps](/apps/pack/)
