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

![I2C BMS Reader screenshot on Flipper Zero](/pack/screens/battery_reader.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/battery_reader.fap` |
| **Author** | gazirov |
| **Version** | `0.4.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/gazirov/battery_reader" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect a smart battery SMBus/I2C interface (3.3V logic only) to Flipper `C0` (pin 16, `SCL`), `C1` (pin 15, `SDA`), and `GND`; power the battery from its own pack, never from Flipper GPIO.
- Open `Apps → GPIO → I2C BMS Reader` to scan the bus, read SBS metrics (voltage, current, charge, capacity, cycles, per-cell voltages), and export dated reports to the SD card.
- Auto-detects DJI `BQ40z307`/`BQ9003` and `BQ30z55`/`BQ30z554` profiles with DJI/TI `Unseal` and `Full Access` presets, hold-to-confirm `Clear PF`, and `Seal / Reset Access`.
- Safety: repair physical faults before clearing PF, always re-seal after servicing, and avoid damaged packs; BQ30 writes are blocked if any cell is `< 3600 mV`, `> 4400 mV`, or spread `> 200 mV`.

## Pack notes

SBS battery reader/service tool for TI BQ30/BQ40 controllers (via I2C).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/gazirov/battery_reader)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← All Pack Apps](/apps/pack/)
