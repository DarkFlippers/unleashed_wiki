---
title: "[HC-SR] Dist. Sensor"
description: "HC-SR(04) Distance sensor reader."
pack: base
category: "GPIO"
appid: "hc_sr04"
lastUpdated: false
original: ["https://github.com/Sanqui/flipperzero-firmware/tree/hc_sr04", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/hc_sr04"]
---
# [HC-SR] Dist. Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hc_sr04.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

HC-SR(04) Distance sensor reader.

![[HC-SR] Dist. Sensor screenshot on Flipper Zero](/pack/screens/hc_sr04.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/hc_sr04.fap` |
| **Author** | @xMasterX (first implementation by @Sanqui) |
| **Version** | `1.1` |
| **Official Catalog** | Not in official catalog |

## How to use

- Wire an HC-SR04 ultrasonic sensor to `5V` (pin 1), `GND`, `TX` (pin 13), and `RX` (pin 14).
- Open `Apps → GPIO → Sensors → [HC-SR] Dist. Sensor` to read live distance measurements on screen.

## Pack notes

(original by Sanqui) - How to connect -> (5V -> VCC) / (GND -> GND) / (13\.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Sanqui/flipperzero-firmware/tree/hc_sr04)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/hc_sr04)
- [← All Pack Apps](/apps/pack/)
