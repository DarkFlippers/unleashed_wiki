---
title: "MIFARE Classic Editor"
description: "Application for viewing and editing MIFARE Classic .nfc files."
pack: base
category: "NFC"
appid: "mfc_editor"
lastUpdated: false
original: ["https://github.com/TollyH/flipper-apps/tree/main/mfc-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor"]
---
# MIFARE Classic Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfc_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Application for viewing and editing MIFARE Classic .nfc files.

![MIFARE Classic Editor screenshot on Flipper Zero](/pack/screens/mfc_editor.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | NFC |
| **Subfolder** | `MIFARE` |
| **SD path** | `/ext/apps/NFC/MIFARE/mfc_editor.fap` |
| **Author** | TollyH |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/mfc_editor) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/TollyH/flipper-apps/tree/main/mfc-editor" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → MIFARE → MIFARE Classic Editor` and load a saved MIFARE Classic Mini (0.3K), 1K, or 4K `.nfc` dump (4- or 7-byte UID).
- Browse data by sector and block to edit raw blocks or dedicated fields (`UID`, `BCC`, `Manufacturer Bytes`, `Key A`, `Key B`, `Access Bits`, `User Byte`).
- On 4-byte UID cards, use the built-in `BCC` check to detect and fix invalid BCC bytes; if an emulation `.shd` shadow file exists, choose whether to edit the `.nfc` or `.shd` file.
- Access bit bracket values show check-bit expectations and auto-fix on edit; invalid check bits disable an entire sector on real cards, and readable `Key B` cannot authenticate.

## Pack notes

edit dumps on flipper.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/TollyH/flipper-apps/tree/main/mfc-editor)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/mfc_editor)
- [← All Pack Apps](/apps/pack/)
