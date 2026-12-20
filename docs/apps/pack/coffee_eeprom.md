---
title: "Coffee EEPROM"
description: "Read and edit EEPROM memory chips from compatible espresso and coffee machines over GPIO."
pack: extra
category: "GPIO"
appid: "coffee_eeprom"
lastUpdated: false
original: ["https://github.com/wh00hw/Coffee-EEPROM-FAP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom"]
---
# Coffee EEPROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coffee_eeprom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Read and edit EEPROM memory chips from compatible espresso and coffee machines over GPIO.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Programmers` |
| **SD path** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Author** | wh00hw |
| **Official Catalog** | Not in official catalog |

## How to use

- Wire the target coffee machine EEPROM chip to Flipper I2C pins (`C0` SCL / `C1` SDA).
- Open `Apps → GPIO → Programmers → Coffee EEPROM` to read, modify, and write chip contents.
- EEPROM `.bin` dumps are stored in `/ext/apps_data/coffee_eeprom/Dump`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← All Pack Apps](/apps/pack/)
