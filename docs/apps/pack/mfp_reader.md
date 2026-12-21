---
title: "MFP Reader"
description: "MIFARE Plus SL3 reader, dumper and emulator."
pack: extra
category: "NFC"
appid: "mfp_reader"
lastUpdated: false
original: ["https://github.com/Defensor7/flipperzero-mfp-reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader"]
---
# MFP Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfp_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

MIFARE Plus SL3 reader, dumper and emulator.

![MFP Reader screenshot on Flipper Zero](/pack/screens/mfp_reader.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **Subfolder** | `MIFARE` |
| **SD path** | `/ext/apps/NFC/MIFARE/mfp_reader.fap` |
| **Author** | Defensor7 |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/mfp_reader) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Defensor7/flipperzero-mfp-reader" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → MIFARE → MFP Reader`, select `Read card`, and hold a MIFARE Plus SL3 card to the Flipper back to view `Card Info` (UID, SAK, ATQA, ATS, BCC).
- Press `Right` (`Dump`) to run a dictionary attack using bundled defaults plus extra `.dic` files on the SD card; a live grid marks sectors with both `KeyA` and `KeyB` recovered.
- Inspect blocks in `View dump`, save versioned `.mfp` dumps to `/ext/apps_data/mfp_reader`, or open `Saved cards` to `Emulate` or `Delete`.
- Choose `Writable` (persists reader writes) or `Read-only (discard)` for full SL3 emulation; emulation-only dumps can also be placed in `/ext/mfp_emuonly`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Defensor7/flipperzero-mfp-reader)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/mfp_reader)
- [← All Pack Apps](/apps/pack/)
