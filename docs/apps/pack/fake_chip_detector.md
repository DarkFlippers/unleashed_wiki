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

![Fake Chip Detector screenshot on Flipper Zero](/pack/screens/fake_chip_detector.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/hleserg/flipper-fake-chip-detector" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire your I2C sensor (`3.3V` only, ground first): pin 8 → `GND`, pin 9 → `3V3`, pin 15 → `SDA`, pin 16 → `SCL`; `How to wire` shows live connection lines and detects miswired `SDA` pull-ups on other pins.
- Open `Apps → GPIO → Programmers → Fake Chip Detector` and run `Scan I2C bus` or `Scan 1-Wire` to identify 82 supported parts by register ID and plain-language role (e.g., BMP280 vs BME280, MPU6500 vs MPU9250).
- Run `Live tests` (including custom tests from SD card) to verify the sensor actually works and generate an on-screen verification report.
- Use `UART self-test` and `Settings` to configure probe speed, notifications, and auto-save logging.

## Pack notes

Reads an I2C sensor's factory ID register to tell whether it really is the chip it was sold as.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/hleserg/flipper-fake-chip-detector)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← All Pack Apps](/apps/pack/)
