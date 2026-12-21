---
title: "ULCFKey"
description: "Crack counterfeit ULC cards."
pack: extra
category: "NFC"
appid: "ulcfkey"
lastUpdated: false
original: ["https://github.com/noproto", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey"]
---
# ULCFKey

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ulcfkey.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Crack counterfeit ULC cards.

![ULCFKey screenshot on Flipper Zero](/pack/screens/ulcfkey.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **Subfolder** | `MIFARE` |
| **SD path** | `/ext/apps/NFC/MIFARE/ulcfkey.fap` |
| **Author** | noproto |
| **Official Catalog** | Not in official catalog |

## How to use

- Open `Apps → NFC → MIFARE → ULCFKey` and hold a counterfeit MIFARE Ultralight C tag against the Flipper Zero's NFC antenna.
- Work with `.nfc` dumps under `/ext/nfc`; user keys and logs write to `/ext/nfc/assets/mf_ultralight_c_dict_user.nfc` and `/ext/nfc/.ulcfkey.log`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/noproto)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ulcfkey)
- [← All Pack Apps](/apps/pack/)
