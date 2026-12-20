---
title: "Fake Chip Detector"
description: "Check whether an I2C sensor really is the chip it was sold as, before you solder it in."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Check whether an I2C sensor really is the chip it was sold as, before you solder it in.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Programmers` |
| **SD path** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Author** | hleserg |
| **Version** | `0.13` |
| **Official Catalog** | Not in official catalog |

## How to use

- Wire your I2C sensor (ground first, 3.3V only): pin 8 → GND, pin 9 → 3V3, pin 15 → SDA, pin 16 → SCL.
- Open `Apps → GPIO → Programmers → Fake Chip Detector` and select `Scan I2C bus` or `Scan 1-Wire` (see `How to wire` for guidance).
- Use `Live tests`, `UART self-test`, and `Settings` to configure probe speed, notifications, and auto-save logging.

## Pack notes

Reads an I2C sensor's factory ID register to tell whether it really is the chip it was sold as.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/hleserg/flipper-fake-chip-detector)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← All Pack Apps](/apps/pack/)
