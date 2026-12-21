---
title: "SaFlip"
description: "SaFlip Hospitality Tool for Flipper Zero."
pack: extra
category: "NFC"
appid: "saflip"
lastUpdated: false
original: ["https://github.com/aaronjamt/saflip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip"]
---
# SaFlip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/saflip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

SaFlip Hospitality Tool for Flipper Zero.

![SaFlip screenshot on Flipper Zero](/pack/screens/saflip.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **Subfolder** | `Access` |
| **SD path** | `/ext/apps/NFC/Access/saflip.fap` |
| **Author** | Aaronjamt |
| **Version** | `0.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/aaronjamt/saflip" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → Access → SaFlip` to work with MIFARE Classic (MFC) Saflok credentials and locks (`Read Card`, `Create`, or `Saved` `.nfc` files).
- Inspect or modify Basic Access data, variable keys, UID (`Edit`, `Change UID`, `Info`), or read lock/card log entries in real time.
- Use `Emulate`, `Write`, `Save`, or `Save as NFC` (to `/ext/nfc`); note `Write` auto-formats for the presented card (ignoring the `Edit`/`Create` card type) and Variable Key `Optional Function` is untested.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/aaronjamt/saflip)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/saflip)
- [← All Pack Apps](/apps/pack/)
