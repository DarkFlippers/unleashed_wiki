---
title: "Mifare Fuzzer"
description: "App emulates Mifare Classic cards with various UIDs to check how reader reacts on them."
pack: extra
category: "NFC"
appid: "mifare_fuzzer"
lastUpdated: false
original: ["https://github.com/spheeere98/mifare_fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer"]
---
# Mifare Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mifare_fuzzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

App emulates Mifare Classic cards with various UIDs to check how reader reacts on them.

![Mifare Fuzzer screenshot on Flipper Zero](/pack/screens/mifare_fuzzer.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **Subfolder** | `MIFARE` |
| **SD path** | `/ext/apps/NFC/MIFARE/mifare_fuzzer.fap` |
| **Author** | @spheeere98 @Sil333033 |
| **Version** | `1.5` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/mifare_fuzzer) |

## How to use

- Open `Apps → NFC → MIFARE → Mifare Fuzzer` and pick `Classic 1k`, `Classic 4k`, `Ultralight`, or `From file` (`.nfc` in `/ext/nfc`).
- Choose `Test Values`, `Random Values`, or `Load UIDs from file` (`.txt` lists in `/ext/mifare_fuzzer`).
- Hold the Flipper to a reader to cycle emulated UIDs and test how the reader responds.

## Pack notes

Fixed crash on exit. / Update!: Ported to new NFC API by @Sil333033.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/spheeere98/mifare_fuzzer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/mifare_fuzzer)
- [← All Pack Apps](/apps/pack/)
