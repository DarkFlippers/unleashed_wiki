---
title: "Deauther v2"
description: "Works with ESP8266 Deauther v2 by @SpacehuhnTech (github)."
pack: extra
category: "GPIO"
appid: "esp8266_wifi_deauther_v2"
lastUpdated: false
original: ["https://github.com/Timmotools/flipperzero_esp8266_deautherv2", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wifi_deauther"]
---
# Deauther v2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_wifi_deauther_v2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Works with ESP8266 Deauther v2 by @SpacehuhnTech (github).

![Deauther v2 screenshot on Flipper Zero](/pack/screens/esp8266_wifi_deauther_v2.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP8266` |
| **SD path** | `/ext/apps/GPIO/ESP8266/esp8266_wifi_deauther_v2.fap` |
| **Author** | @Timmotools & @xMasterX |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Timmotools/flipperzero_esp8266_deautherv2" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a NodeMCU/ESP8266 flashed with stock SpacehuhnTech ESP8266 Deauther v2 firmware: `G` → `GND`, `VIN` → `5V` (pin 1), `RX` → `U_TX` (pin 13), `TX` → `U_RX` (pin 14).
- Open `Apps → GPIO → ESP8266 → Deauther v2` to scan Wi-Fi targets and trigger deauther commands directly from the Flipper.
- No custom ESP firmware fork is required—standard SpacehuhnTech v2 binaries work out of the box.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Timmotools/flipperzero_esp8266_deautherv2)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wifi_deauther)
- [← All Pack Apps](/apps/pack/)
