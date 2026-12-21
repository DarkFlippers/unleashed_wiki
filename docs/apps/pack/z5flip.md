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

![Z5Flip screenshot on Flipper Zero](/pack/screens/z5flip.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Tobirg/z5flip" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Disconnect Z-5R 12V power and wire its 2x4 jumper header: `2` (`SDA`)→`C1` (`pin 15`), `6` (`SCL`)→`C0` (`pin 16`), `5` (EEPROM power)→`5V` (`pin 1`), `7`/`8`→`GND` (`pin 18`); leave header `1` unconnected.
- Open `Apps → GPIO → Programmers → Z5Flip` (`Info / connection` shows wiring) and run `Read: controller / file` (auto-saves `controller_last.bin` or loads 4/8 KB `.bin` from `/ext/apps_data/z5flip/`).
- In `Base`, use `Add key` (Normal/Master/Blocking/Inactive via DS1990 iButton, EM4100/H10301 RFID, `.ibtn`/`.rfid`, or 12 hex digits) and `Set open time`.
- Use `Edit keys list` to filter, change types, delete, or export to `/ext/ibutton/` and `/ext/lfrfid/`, then `Save to: controller / file / both` (verified with backup prompt) or `Erase controller`.

## Pack notes

Read, edit and write IronLogic Z-5R access controller key bases directly over I2C EEPROM (24C64/24C32), BaseZ5R `.bin` import/export and `.ibtn`/`.rfid` key export.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Tobirg/z5flip)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/z5flip)
- [← All Pack Apps](/apps/pack/)
