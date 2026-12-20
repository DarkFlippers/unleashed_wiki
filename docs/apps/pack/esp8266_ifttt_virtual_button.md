---
title: "IFTTT Btn"
description: "Trigger IFTTT webhooks over Wi-Fi using an external ESP8266 board connected to GPIO."
pack: extra
category: "GPIO"
appid: "esp8266_ifttt_virtual_button"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt"]
---
# IFTTT Btn

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_ifttt_virtual_button.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Trigger IFTTT webhooks over Wi-Fi using an external ESP8266 board connected to GPIO.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP8266` |
| **SD path** | `/ext/apps/GPIO/ESP8266/esp8266_ifttt_virtual_button.fap` |
| **Author** | bolknote |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/hangman) |

## How to use

- Connect an ESP8266 board to Flipper UART (`TX` 13 / `RX` 14) and configure credentials in `/ext/apps_data/ifttt/config/config.settings`.
- Open `Apps → GPIO → ESP8266 → IFTTT Btn` and select `Send IFTTT command` to fire your webhook.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/hangman)
- [← All Pack Apps](/apps/pack/)
