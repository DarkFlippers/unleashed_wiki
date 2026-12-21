---
title: "[ESP8266] Deauther"
description: "DSTIKE Deauther module interface, based on ESP8266."
pack: base
category: "GPIO"
appid: "esp8266_deauther"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth"]
---
# [ESP8266] Deauther

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_deauther.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

DSTIKE Deauther module interface, based on ESP8266.

![[ESP8266] Deauther screenshot on Flipper Zero](/pack/screens/esp8266_deauther.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP8266` |
| **SD path** | `/ext/apps/GPIO/ESP8266/esp8266_deauther.fap` |
| **Author** | @SequoiaSan & @xMasterX |
| **Version** | `1.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Attach a DSTIKE Deauther board or Wemos D1 Mini (flashed with the companion ESP8266 `.bin`) to Flipper UART (`TX` 13 / `RX` 14) and `5V` (pin 1).
- Open `Apps → GPIO → ESP8266 → [ESP8266] Deauther` to scan Wi-Fi networks and run deauth actions.
- Controls: `Up`/`Down` navigate lists (hold to scroll continuously), `OK` selects, `Back` steps up one menu, and long-press `Back` exits the app.

## Detailed guide

- [Read the full wiki guide for this app](/gpio/esp32)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth)
- [← All Pack Apps](/apps/pack/)
