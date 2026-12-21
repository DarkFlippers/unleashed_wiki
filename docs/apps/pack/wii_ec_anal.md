---
title: "Wii EC Analyser"
description: "Application to test Wii Extension Controllers."
pack: extra
category: "GPIO"
appid: "wii_ec_anal"
lastUpdated: false
original: ["https://github.com/csBlueChip/FlipperZero_WiiEC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal"]
---
# Wii EC Analyser

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wii_ec_anal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Application to test Wii Extension Controllers.

![Wii EC Analyser screenshot on Flipper Zero](/pack/screens/wii_ec_anal.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/wii_ec_anal.fap` |
| **Author** | @csBlueChip |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/csBlueChip/FlipperZero_WiiEC" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a Wii Extension Controller (via WiiChuck/Nunchucky) to Flipper I2C: `+3V3`→`pin 9`, `SCL`→`C0` (`pin 16`), `SDA`→`C1` (`pin 15`), `GND`→`pin 18`.
- Warning: WiiChuck/Nunchucky adapters lack polarization—double-check pin orientation before connecting to avoid reverse voltage.
- Open `Apps → GPIO → Testers → Wii EC Analyser` (splash clears on any key or after 3.5 s) to test and calibrate official Nunchucks and Classic Controllers.
- Only controllers supporting encryption-bypass init work; on the wait screen, press `Left` for the splash screen or `Back` to exit.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/csBlueChip/FlipperZero_WiiEC)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wii_ec_anal)
- [← All Pack Apps](/apps/pack/)
