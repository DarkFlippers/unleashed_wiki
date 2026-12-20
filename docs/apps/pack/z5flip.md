---
title: "Z5Flip"
description: "Z5Flip: IronLogic Z-5R key base editor."
pack: extra
category: "GPIO"
appid: "z5flip"
lastUpdated: false
original: ["https://github.com/Tobirg/z5flip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip"]
---
# Z5Flip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/z5flip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Z5Flip: IronLogic Z-5R key base editor.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Programmers` |
| **SD path** | `/ext/apps/GPIO/Programmers/z5flip.fap` |
| **Author** | Tobirg |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/z5flip) |

## How to use

- Wire an IronLogic Z-5R I2C EEPROM (24C64/24C32) to Flipper `C0` (pin 16, SCL) and `C1` (pin 15, SDA).
- Open `Apps → GPIO → Programmers → Z5Flip` to read, edit, mark, delete, and write key base entries.
- Import/export BaseZ5R `.bin` files in `/ext/apps_data/z5flip`, or export keys as `.ibtn` (`/ext/ibutton`) and `.rfid` (`/ext/lfrfid`).

## Pack notes

Read, edit and write IronLogic Z-5R access controller key bases directly over I2C EEPROM (24C64/24C32), BaseZ5R `.bin` import/export and `.ibtn`/`.rfid` key export.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/Tobirg/z5flip)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/z5flip)
- [← All Pack Apps](/apps/pack/)
