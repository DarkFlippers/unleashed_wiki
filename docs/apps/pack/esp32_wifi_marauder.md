---
title: "[ESP32] WiFi Marauder"
description: "Requires a connected dev board running Marauder FW. See install instructions from UberGuidoZ here."
pack: base
category: "GPIO"
appid: "esp32_wifi_marauder"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-wifi-marauder", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion"]
---
# [ESP32] WiFi Marauder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp32_wifi_marauder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Requires a connected dev board running Marauder FW. See install instructions from UberGuidoZ here.

![[ESP32] WiFi Marauder screenshot on Flipper Zero](/pack/screens/esp32_wifi_marauder.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/esp32_wifi_marauder.fap` |
| **Author** | 0xchocolate |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/esp32_wifi_marauder) |

## How to use

- Connect an ESP32 board running Marauder firmware via UART (`TX 13` / `RX 14`) and `5V` GPIO (pin 1).
- Open `Apps → GPIO → ESP32 → [ESP32] WiFi Marauder`, run `Scan` and `Select`, then start `Sniff`, `Deauth`, `Probe`, or `Beacon` tasks.
- Save console logs or `.pcap` captures directly to the SD card when using a Marauder build compiled with `WRITE_PACKETS_SERIAL`.

## Pack notes

Saving .pcap on flipper microSD by tcpassos -> Only with custom marauder build (It is necessary to uncomment "#define WRITE_PACKETS_SERIAL" in configs.h (in marauder fw) and compile the firmware for the wifi board.) Or download precompiled build -> Download esp32_marauder_ver_flipper_sd_serial.bin.

## Detailed guide

- [Read the full wiki guide for this app](/gpio/esp32)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/0xchocolate/flipperzero-wifi-marauder)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_marauder_companion)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/esp32_wifi_marauder)
- [← All Pack Apps](/apps/pack/)
