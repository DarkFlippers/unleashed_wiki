---
title: "Nearby Files"
description: "A GPS-enabled file browser that displays files sorted by distance from your current location."
pack: base
category: "GPIO"
appid: "nearby_files"
lastUpdated: false
original: ["https://github.com/Stichoza/flipper-nearby-files", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files"]
---
# Nearby Files

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nearby_files.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

A GPS-enabled file browser that displays files sorted by distance from your current location.

![Nearby Files screenshot on Flipper Zero](/pack/screens/nearby_files.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `GPS` |
| **SD path** | `/ext/apps/GPIO/GPS/nearby_files.fap` |
| **Author** | Stichoza |
| **Version** | `1.8` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/nearby_files) |

## How to use

- Open `Apps → GPIO → GPS → Nearby Files` and pick `UART module (NMEA)` or `Companion app (RPC)` along with the matching baud rate.
- For UART GPS, wire `3.3V` (pin 9), `GND` (pin 11), `TX 13` to GPS RX, and `RX 14` to GPS TX (set `Listen UART` to `None` if unstable).
- Browse geo-tagged `.sub`, `.nfc`, `.rfid`, and `.ibtn` files sorted by distance, and click any entry to launch its native app.

## Pack notes

With add to file option and GPS Baudrate settings.

## Detailed guide

- [Read the full wiki guide for this app](/apps/nearby-files)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Stichoza/flipper-nearby-files)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/nearby_files)
- [← All Pack Apps](/apps/pack/)
