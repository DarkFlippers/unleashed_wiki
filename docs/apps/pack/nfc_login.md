---
title: "NFC Login"
description: "NFC based desktop login using USB HID or BLE HID."
pack: extra
category: "NFC"
appid: "nfc_login"
lastUpdated: false
original: ["https://github.com/Play2BReal/NFC-Login", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login"]
---
# NFC Login

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_login.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

NFC based desktop login using USB HID or BLE HID.

![NFC Login screenshot on Flipper Zero](/pack/screens/nfc_login.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/nfc_login.fap` |
| **Author** | Play2BReal |
| **Version** | `1.1.3` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Play2BReal/NFC-Login" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect the Flipper to your computer via USB HID or BLE HID and open `Apps → NFC → NFC Login` (first launch prompts for an optional AES-256-CBC passcode tied to your Flipper's secure enclave).
- Choose `Add NFC Card` (or import from `.nfc`), name it, tap the tag, and assign a password; manage saved entries in `List Cards` (stored in `/ext/apps_data/nfc_login`).
- Select `Start Scan` and tap a registered tag to auto-type its password; press `Back` to stop scanning.
- In `Settings`, switch USB/BLE mode, adjust delays, Enter behavior, `.kl` layouts (`/ext/badusb/assets/layouts`), or `Active Scan` (`ON` keeps field active; `OFF` requires pressing `OK` per scan).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Play2BReal/NFC-Login)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← All Pack Apps](/apps/pack/)
