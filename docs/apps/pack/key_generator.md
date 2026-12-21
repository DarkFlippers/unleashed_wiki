---
title: "EM4100 Key generator"
description: "Generates EM4100 key lists from selected rfid key file for RFID fuzzer app."
pack: extra
category: "RFID"
appid: "key_generator"
lastUpdated: false
original: ["https://github.com/Milk-Cool/fz-em4100-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator"]
---
# EM4100 Key generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/key_generator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Generates EM4100 key lists from selected rfid key file for RFID fuzzer app.

![EM4100 Key generator screenshot on Flipper Zero](/pack/screens/key_generator.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | RFID |
| **SD path** | `/ext/apps/RFID/key_generator.fap` |
| **Author** | @Milk-Cool |
| **Version** | `1.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/key_generator) |

## How to use

- Open `Apps → RFID → EM4100 Key generator` and select an existing EM4100 `.rfid` key file from `/ext/lfrfid`.
- Generate the derived key list, saved to `/ext/rfidfuzzer/generated.txt` for use with the RFID Fuzzer app.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Milk-Cool/fz-em4100-generator)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/key_generator)
- [← All Pack Apps](/apps/pack/)
