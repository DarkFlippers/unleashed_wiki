---
title: "Lightmeter"
description: "Lightmeter app for photography."
pack: base
category: "GPIO"
appid: "lightmeter"
lastUpdated: false
original: ["https://github.com/oleksiikutuzov/flipperzero-lightmeter", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter"]
---
# Lightmeter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lightmeter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lightmeter app for photography.

![Lightmeter screenshot on Flipper Zero](/pack/screens/lightmeter.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/lightmeter.fap` |
| **Author** | Oleksii Kutuzov |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/lightmeter) |

## How to use

- Wire a BH1750 or MAX44009 I2C light sensor to `3.3V`, `GND`, `C0` (`SCL`), and `C1` (`SDA`) (verify via `Help and Pinout`).
- Open `Apps → GPIO → Sensors → Lightmeter` and select your `Sensor`, `I2C address`, and `Resolution`.
- Adjust `ISO`, `ND factor`, and `Diffusion dome` for exposure readings, or toggle `Lux meter only` for raw lux output.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/oleksiikutuzov/flipperzero-lightmeter)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/lightmeter)
- [← All Pack Apps](/apps/pack/)
