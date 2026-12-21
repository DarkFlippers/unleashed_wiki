---
title: "NFC Magic"
description: "Application for writing to NFC tags with modifiable sector 0."
pack: base
category: "NFC"
appid: "nfc_magic"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic"]
---
# NFC Magic

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_magic.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Application for writing to NFC tags with modifiable sector 0.

![NFC Magic screenshot on Flipper Zero](/pack/screens/nfc_magic.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | NFC |
| **Subfolder** | `MIFARE` |
| **SD path** | `/ext/apps/NFC/MIFARE/nfc_magic.fap` |
| **Version** | `2.4` |
| **Official Catalog** | [Official (OFW)](https://lab.flipper.net/apps/nfc_magic) |

## How to use

- Open `Apps → NFC → MIFARE → NFC Magic` and hold a magic (writable sector-0) tag to the Flipper to identify it.
- Use `Write` (with a `.nfc` file), `Write UID`, `Dump`, or `Wipe` to program or clear the tag.
- Run chip-specific options like `Auth With Password`, `Change password`, `Set Shadow Mode`, and Direct Write Mode toggles as needed.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/nfc_magic)
- [← All Pack Apps](/apps/pack/)
