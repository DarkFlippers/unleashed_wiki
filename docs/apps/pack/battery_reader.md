---
title: "I2C BMS Reader"
description: "SBS battery reader and service tool for TI BQ30/BQ40 controllers."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

SBS battery reader and service tool for TI BQ30/BQ40 controllers.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/battery_reader.fap` |
| **Author** | gazirov |
| **Version** | `0.4.0` |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect a TI BQ30/BQ40 smart battery SMBus/I2C interface to Flipper `C0` (pin 16, SCL), `C1` (pin 15, SDA), and GND.
- Open `Apps → GPIO → I2C BMS Reader` to read SBS battery metrics and run service operations.

## Pack notes

SBS battery reader/service tool for TI BQ30/BQ40 controllers (via I2C).

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/gazirov/battery_reader)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← All Pack Apps](/apps/pack/)
