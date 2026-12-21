---
title: "Passport Reader"
description: "Read electronic passports and eMRTD travel documents over NFC using BAC authentication."
pack: extra
category: "NFC"
appid: "passy"
lastUpdated: false
original: ["https://github.com/bettse/passy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy"]
---
# Passport Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/passy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Read electronic passports and eMRTD travel documents over NFC using BAC authentication.

![Passport Reader screenshot on Flipper Zero](/pack/screens/passy.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/passy.fap` |
| **Author** | bettse |
| **Version** | `1.6` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/passy) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/bettse/passy" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → Passport Reader` and enter the passport's MRZ BAC credentials: passport number, date of birth, and date of expiry.
- Hold the back of the Flipper Zero flat against the ePassport / eMRTD NFC chip to authenticate and read its data.
- Enable Flipper `Debug` mode to unlock the hidden `Advanced` menu for inspecting additional Data Groups (DGs).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/bettse/passy)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/passy)
- [← All Pack Apps](/apps/pack/)
