---
title: "ESP Flasher"
description: "QuickFlash mode and other changes by @WillyJL, Marauder firmware source, BlackMagic firmware source."
pack: extra
category: "GPIO"
appid: "esp_flasher"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-esp-flasher", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher"]
---
# ESP Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp_flasher.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

QuickFlash mode and other changes by @WillyJL, Marauder firmware source, BlackMagic firmware source.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Author** | 0xchocolate |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/esp_flasher) |

## How to use

- Connect your ESP board to Flipper UART (`TX` 13 / `RX` 14), 5V (pin 1), and optional boot/reset GPIO pins.
- Open `Apps → GPIO → ESP32 → ESP Flasher` to flash firmware (such as Marauder or BlackMagic) using standard or QuickFlash mode.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/esp_flasher)
- [← All Pack Apps](/apps/pack/)
