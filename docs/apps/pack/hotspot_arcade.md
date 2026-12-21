---
title: "Hotspot Arcade"
description: "Host an offline multiplayer game hotspot on an ESP32 WiFi board (official S2 dev board, WROOM, or C5)."
pack: extra
category: "GPIO"
appid: "hotspot_arcade"
lastUpdated: false
original: ["https://github.com/tarikbc/hotspot-arcade", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade"]
---
# Hotspot Arcade

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hotspot_arcade.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Host an offline multiplayer game hotspot on an ESP32 WiFi board (official S2 dev board, WROOM, or C5).

![Hotspot Arcade screenshot on Flipper Zero](/pack/screens/hotspot_arcade.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/hotspot_arcade.fap` |
| **Author** | Tarik Caramanico |
| **Version** | `1.10.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/hotspot_arcade) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/tarikbc/hotspot-arcade" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Attach a supported ESP32 board (Official WiFi Dev Board `ESP32-S2`, `ESP32 WROOM`, or `ESP32-C5`) to UART (`TX` 13 / `RX` 14) and `5V` (pin 1).
- Open `Apps → GPIO → ESP32 → Hotspot Arcade`, pick your board model, and start the open Wi-Fi AP; nearby phones join via captive portal in their browser with no internet or app install.
- Flipper runs lobby/scoreboard while ESP32 hosts 20 phone-driven games (`Trivia` from SD packs, `Would You Rather`, `Word Scramble`, `Spectrum`, `Kiss Marry Kill`, `Secrets`) with emoji avatars and reactions.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/tarikbc/hotspot-arcade)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/hotspot_arcade)
- [← All Pack Apps](/apps/pack/)
