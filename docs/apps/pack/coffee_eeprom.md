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

![Coffee EEPROM screenshot on Flipper Zero](/pack/screens/coffee_eeprom.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Programmers` |
| **SD path** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Author** | wh00hw |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/wh00hw/Coffee-EEPROM-FAP" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire the coffee machine EEPROM to Flipper GPIO: `SDA` → pin 15 (`C1`), `SCL` → pin 16 (`C0`), `VCC` (`3.3V`) → pin 9, `GND` → pin 18, with two `4.7kΩ` pull-up resistors (`SDA`→`VCC` and `SCL`→`VCC`).
- Open `Apps → GPIO → Programmers → Coffee EEPROM` to read the current credit balance on load.
- Controls: press `Left` to load a `.bin` dump from storage, `Right` to dump EEPROM `.bin` to `/ext/apps_data/coffee_eeprom/Dump`, and hold `OK` to enter credit editor mode.
- In credit editor mode, use `Left`/`Right` to move the digit cursor and `Up`/`Down` to set the value (`0.01` to `655.35`).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← All Pack Apps](/apps/pack/)
