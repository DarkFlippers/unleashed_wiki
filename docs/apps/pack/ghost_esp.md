---
title: "Ghost ESP"
description: "Companion app for Ghost ESP firmware on an external ESP32 board: Wi-Fi and BLE scanning, attacks, and packet tools."
pack: extra
category: "GPIO"
appid: "ghost_esp"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app"]
---
# Ghost ESP

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ghost_esp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Companion app for Ghost ESP firmware on an external ESP32 board: Wi-Fi and BLE scanning, attacks, and packet tools.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/ghost_esp.fap` |
| **Author** | bolknote |
| **Version** | `1.8.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/hangman) |

## How to use

- Attach an ESP32 board running Ghost ESP firmware to UART (`TX` 13 / `RX` 14) or LPUART (`C0`/`C1`), with 5V (pin 1) if needed.
- Open `Apps → GPIO → ESP32 → Ghost ESP` to use `Network Scan`, `Evil Portal`, `WiFi Connection`, `AirTag`, `Flipper & Skimmer`, and `IoT Control`.
- Store portal HTML in `/ext/apps_data/ghost/html`; logs, captures, and `settings.ini` live under `/ext/apps_data/ghost_esp/`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/hangman)
- [← All Pack Apps](/apps/pack/)
