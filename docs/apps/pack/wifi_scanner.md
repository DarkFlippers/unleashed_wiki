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

- Attach a compatible ESP8266 WiFi scanner module via UART (`TX 13` / `RX 14`) and `5V` GPIO (pin 1).
- Open `Apps → GPIO → ESP32 → [WiFi] Scanner` to scan and display nearby wireless networks.

## Detailed guide

- [Read the full wiki guide for this app](/gpio/esp32)

## How to get it

Preinstalled in the default Unleashed build and the e build. To install separately, download the Base pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← All Pack Apps](/apps/pack/)
