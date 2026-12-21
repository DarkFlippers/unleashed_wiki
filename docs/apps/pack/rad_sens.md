---
title: "Radiation Sensor"
description: "Works with RadSens external module."
pack: extra
category: "GPIO"
appid: "rad_sens"
lastUpdated: false
original: ["https://github.com/sionyx/flipper_radsens", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens"]
---
# Radiation Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rad_sens.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Works with RadSens external module.

![Radiation Sensor screenshot on Flipper Zero](/pack/screens/rad_sens.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/GPIO/Sensors/rad_sens.fap` |
| **Author** | @sionyx |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/radsens) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/sionyx/flipper_radsens" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a RadSens Geiger-tube dosimeter module to Flipper I2C pins (`C0` SCL / `C1` SDA) and open `Apps → GPIO → Sensors → Radiation Sensor`.
- Press `Up` to toggle a vibration pulse on each detected particle, `Right` to switch to Plot Mode, and `Left` to return to Measurement Mode.
- RadSens continues counting particles while powered, and the app retains accumulated counts between launches.

## Pack notes

works with RadSens module.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/sionyx/flipper_radsens)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_radsens)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/radsens)
- [← All Pack Apps](/apps/pack/)
