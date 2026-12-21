---
title: "NFC APDU Runner"
description: "Run APDU commands from script files."
pack: extra
category: "NFC"
appid: "nfc_apdu_runner"
lastUpdated: false
original: ["https://github.com/SpenserCai/nfc_apdu_runner", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner"]
---
# NFC APDU Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Run APDU commands from script files.

![NFC APDU Runner screenshot on Flipper Zero](/pack/screens/nfc_apdu_runner.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/nfc_apdu_runner.fap` |
| **Author** | SpenserCai |
| **Version** | `0.3` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/nfc_apdu_runner) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/SpenserCai/nfc_apdu_runner" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Save `.apduscr` script files in `/ext/apps_data/nfc_apdu_runner` with `Filetype: APDU Script`, `Version: 1`, `CardType: iso14443_4a` (or `iso14443_4b`), and `Data: ["<HEX>", ...]`.
- Open `Apps → NFC → NFC APDU Runner`, select `Load Script`, and hold the target ISO14443-4A/4B card against the Flipper back to execute commands.
- View live APDU replies on screen and save execution results to `.apdures` files for template/TLV decoding in the companion NARD web analysis platform.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/SpenserCai/nfc_apdu_runner)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/nfc_apdu_runner)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/nfc_apdu_runner)
- [← All Pack Apps](/apps/pack/)
