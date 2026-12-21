---
title: "HID iClass (PicoPass)"
description: "App to communicate with PicoPass(iClass) tags."
pack: base
category: "NFC"
appid: "picopass"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/picopass"]
---
# HID iClass (PicoPass)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/picopass.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

App to communicate with PicoPass(iClass) tags.

![HID iClass (PicoPass) screenshot on Flipper Zero](/pack/screens/picopass.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | NFC |
| **Subfolder** | `Access` |
| **SD path** | `/ext/apps/NFC/Access/picopass.fap` |
| **Version** | `1.23` |
| **Official Catalog** | [Official (OFW)](https://lab.flipper.net/apps/picopass) |

## How to use

- Open `Apps → NFC → Access → HID iClass (PicoPass)` and hold a PicoPass/iClass tag to the Flipper's back to read or inspect it.
- Add custom elite keys to `/ext/apps_data/picopass/assets/iclass_elite_dict_user.txt` for dictionary authentication.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/picopass)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/picopass)
- [← All Pack Apps](/apps/pack/)
