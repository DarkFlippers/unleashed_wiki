---
title: "[WiFi] Scanner"
description: "WiFi scanner module interface, based on ESP8266."
pack: base
category: "GPIO"
appid: "wifi_scanner"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner"]
---
# [WiFi] Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wifi_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

WiFi scanner module interface, based on ESP8266.

![[WiFi] Scanner screenshot on Flipper Zero](/pack/screens/wifi_scanner.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/wifi_scanner.fap` |
| **Author** | @SequoiaSan & @xMasterX |
| **Version** | `1.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Attach an ESP8266 (e.g., Wemos D1 Mini, preferred) or ESP32 flashed with WiFi Scanner firmware via UART (`TX` pin 13 / `RX` pin 14) and `5V` (`pin 1`).
- Open `Apps → GPIO → ESP32 → [WiFi] Scanner` and use `Up`/`Down` on the scan list to browse nearby access points.
- Short-press `OK` to enter monitor mode for locating a specific AP, hold `OK` to rescan, or press `Back` to exit.
- In monitor mode, hold `OK` to rescan, short-press `Back` to return to the scan list, or hold `Back` to exit.

## Detailed guide

- [Read the full wiki guide for this app](/gpio/esp32)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← All Pack Apps](/apps/pack/)
