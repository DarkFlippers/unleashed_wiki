---
title: "USB I2S Audio"
description: "USB Audio Class 1 sound card: stereo 16-bit up to 96 kHz / 24-bit up to 48 kHz, I2S (SAI1) on GPIO header, optional MCLK."
pack: base
category: "USB"
appid: "usb_i2s"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_i2s", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s"]
---
# USB I2S Audio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_i2s.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

USB Audio Class 1 sound card: stereo 16-bit up to 96 kHz / 24-bit up to 48 kHz, I2S (SAI1) on GPIO header, optional MCLK.

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | USB |
| **SD path** | `/ext/apps/USB/usb_i2s.fap` |
| **Author** | xMasterX(MMX) |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/xMasterX/flipper_i2s" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a 3.3V Philips I2S DAC: `pin 5` (`PB3`)→`BCK`, `pin 4` (`PA4`)→`LRCK`/`WS`, `pin 7` (`PC3`)→`DIN`, `pin 9` (`3V3`)→`VCC`, `pin 8`→`GND`.
- For default `Internal` clock (no MCLK): wire `PCM5102A` (`SCK`/`FMT`/`FLT`/`DEMP`→`GND`, `XSMT`→`3V3`) or `MAX98357A` (`SD`→`VIN`); `TDA1541A` needs 16-bit mode and external power.
- Open `Apps → USB → USB I2S Audio`, configure `Clock` (`Internal`, MCLK out, or external oscillator) and `Settings`, then connect via USB (driverless UAC1).
- Streams stereo 16-bit (`32–96 kHz`) or 24-bit (`32–48 kHz`); check `Status` for sample rate, buffer fill, dropouts, host volume/mute, and L/R meters.

## Pack notes

USB Audio Class 1 sound card into an I2S DAC on the GPIO header - stereo 16-bit up to 96kHz / 24-bit up to 48kHz, asynchronous clocking with host volume & mute, selectable MCLK and an in-app wiring guide.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/xMasterX/flipper_i2s)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← All Pack Apps](/apps/pack/)
