---
title: "24Cxx Programmer"
description: "EEPROM 24Cxx programmer via I2C with read, write, erase and dump/restore options."
pack: extra
category: "GPIO"
appid: "24cxxprog"
lastUpdated: false
original: ["https://github.com/kamylwnb/24cxxprog", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog"]
---
# 24Cxx Programmer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/24cxxprog.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

EEPROM 24Cxx programmer via I2C with read, write, erase and dump/restore options.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Programmers` |
| **SD path** | `/ext/apps/GPIO/Programmers/24cxxprog.fap` |
| **Author** | @Dr.Mosfet |
| **Version** | `2.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/24cxxprog) |

## How to use

- Wire a 24Cxx I2C EEPROM chip to Flipper `C0` (`SCL`), `C1` (`SDA`), `3.3V`, and `GND`.
- Open `Apps → GPIO → Programmers → 24Cxx Programmer` to read, write, erase, dump, or restore `.bin` and `.rom` files in `/ext/24cxxprog`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/kamylwnb/24cxxprog)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/24cxxprog)
- [← All Pack Apps](/apps/pack/)
