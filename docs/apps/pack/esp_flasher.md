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

![ESP Flasher screenshot on Flipper Zero](/pack/screens/esp_flasher.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Author** | 0xchocolate |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/esp_flasher) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/0xchocolate/flipperzero-esp-flasher" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect an ESP target (`ESP32`, `ESP8266`, `ESP32-S2`/`S3`, `ESP32-C2`/`C3`, `ESP32-H2`, or Wi-Fi Devboard) to Flipper UART (`TX` 13 / `RX` 14), `5V` (pin 1), and optional boot/reset pins.
- Open `Apps → GPIO → ESP32 → ESP Flasher` to flash firmware directly from the SD card without a PC using standard or `QuickFlash` mode.
- For Marauder on the Wi-Fi Devboard, copy the 3 binaries (`0x1000` bootloader, `0x8000` partitions, `0x10000` firmware; `Boot App` is not needed, while other ESP boards typically use all 4 files).
- Use with care: flash memory offsets are hardcoded per ESP chip family.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/esp_flasher)
- [← All Pack Apps](/apps/pack/)
