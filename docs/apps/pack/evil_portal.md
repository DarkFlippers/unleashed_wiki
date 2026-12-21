---
title: "Evil Portal"
description: "Create an evil captive portal Wi-Fi access point."
pack: extra
category: "GPIO"
appid: "evil_portal"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_evil_portal"]
---
# Evil Portal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/evil_portal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Create an evil captive portal Wi-Fi access point.

![Evil Portal screenshot on Flipper Zero](/pack/screens/evil_portal.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/evil_portal.fap` |
| **Author** | bigbrodude6119 |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/hangman) |

## How to use

- Connect an ESP32 board flashed for Evil Portal over UART (`TX` 13 / `RX` 14) and 5V (pin 1).
- Place portal HTML and configuration files in `/ext/apps_data/evil_portal`.
- Open `Apps → GPIO → ESP32 → Evil Portal` to launch the captive portal AP and monitor captured submissions.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_evil_portal)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/hangman)
- [← All Pack Apps](/apps/pack/)
