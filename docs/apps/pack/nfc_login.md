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

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/nfc_login.fap` |
| **Author** | Play2BReal |
| **Version** | `1.1.3` |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect the Flipper Zero to your computer over USB HID or BLE HID, then open `Apps → NFC → NFC Login`.
- Use `Add NFC Card` to enroll a tag, review entries in `List Cards`, and choose `Start Scan` to authenticate when a registered tag is tapped.
- Configure behavior in `Settings`; `.kl` keyboard layouts load from `/ext/badusb/assets/layouts` and app data lives in `/ext/apps_data/nfc_login`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/Play2BReal/NFC-Login)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← All Pack Apps](/apps/pack/)
