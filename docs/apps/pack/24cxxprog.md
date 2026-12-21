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

![24Cxx Programmer screenshot on Flipper Zero](/pack/screens/24cxxprog.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/kamylwnb/24cxxprog" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a 24Cxx I2C EEPROM chip to Flipper `C0` (`SCL`), `C1` (`SDA`), `3.3V`, and `GND`.
- Open `Apps → GPIO → Programmers → 24Cxx Programmer` to read (scrollable hex viewer), write specific addresses, or erase by byte, page, or full chip.
- Dump or restore `.bin` and `.rom` backups in `/ext/24cxxprog` with live progress feedback.
- Configure I2C address (`0x50`–`0x57`), auto/manual memory size (`1KB`–`64KB`+), and page size (`8`–`256` bytes); settings persist across launches.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/kamylwnb/24cxxprog)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/24cxxprog)
- [← All Pack Apps](/apps/pack/)
