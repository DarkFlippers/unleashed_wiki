---
title: "[GPIO] i2c Tools"
description: "Original link Set of i2c tools for Flipper Zero."
pack: base
category: "GPIO"
appid: "i2ctools"
lastUpdated: false
original: ["https://github.com/NaejEL/flipperzero-i2ctools", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools"]
---
# [GPIO] i2c Tools

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/i2ctools.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Original link Set of i2c tools for Flipper Zero.

![[GPIO] i2c Tools screenshot on Flipper Zero](/pack/screens/i2ctools.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/i2ctools.fap` |
| **Author** | @NaejEL |
| **Version** | `1.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/i2ctools) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/NaejEL/flipperzero-i2ctools" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire your `3.3V` I2C target to `C0` (`SCL`, pin 16), `C1` (`SDA`, pin 15), and `GND`; use an I2C isolator such as `ISO1541` if target logic voltage is uncertain.
- Open `Apps → GPIO → [GPIO] i2c Tools` to run `Scanner` (find peripheral addresses), `Sender` (send commands and read responses), or sniff bus traffic.

## Pack notes

C0 -> SCL / C1 -> SDA / GND -> GND.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/NaejEL/flipperzero-i2ctools)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/i2ctools)
- [← All Pack Apps](/apps/pack/)
