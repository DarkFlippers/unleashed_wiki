---
title: "NFC Maker"
description: "Create NFC files for BT MACs, Contacts, Links, Emails, Phones, Text and WiFis."
pack: base
category: "NFC"
appid: "nfc_maker"
lastUpdated: false
original: ["https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker"]
---
# NFC Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Create NFC files for BT MACs, Contacts, Links, Emails, Phones, Text and WiFis.

![NFC Maker screenshot on Flipper Zero](/pack/screens/nfc_maker.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/nfc_maker.fap` |
| **Author** | @WillyJL |
| **Version** | `2.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → NFC Maker` and pick an NDEF template (`HTTPS Link`, `Plain URL`, `WiFi Login`, `Contact Vcard`, `Bluetooth MAC`, `Mail Address`, `Text Note`, or `Empty`).
- Pick a target tag type: `NTAG 203/213/215/216`, `NTAG I2C 1K/2K`, `MIFARE Classic 0.3K/1K/4K`, or `SLIX`/`SLIX-S`/`SLIX-L`/`SLIX2`.
- Fill in the fields (`Open`, `WPA 2 Personal`, or `WPA 2 Enterprise` for Wi-Fi) and save the generated `.nfc` file to `/ext/nfc`.
- Emulate or write the saved file from `NFC → Saved`; note that iOS/iPhones do not support some NDEF types such as `Contact Vcard` and `WiFi Login`.

## Pack notes

make tags with URLs, Wifi and other things.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker)
- [← All Pack Apps](/apps/pack/)
