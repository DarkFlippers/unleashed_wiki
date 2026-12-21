---
title: "ESP Flasher"
description: "QuickFlash-Modus und weitere Änderungen von @WillyJL, Marauder-Firmware-Quelle, BlackMagic-Firmware-Quelle."
pack: extra
category: "GPIO"
appid: "esp_flasher"
lastUpdated: false
original: ["https://github.com/0xchocolate/flipperzero-esp-flasher", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher"]
---
# ESP Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp_flasher.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

QuickFlash-Modus und weitere Änderungen von @WillyJL, Marauder-Firmware-Quelle, BlackMagic-Firmware-Quelle.

![ESP Flasher-Screenshot auf dem Flipper Zero](/pack/screens/esp_flasher.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/esp_flasher.fap` |
| **Autor** | 0xchocolate |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/esp_flasher) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/0xchocolate/flipperzero-esp-flasher" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein ESP-Zielgerät (`ESP32`, `ESP8266`, `ESP32-S2`/`S3`, `ESP32-C2`/`C3`, `ESP32-H2` oder Wi-Fi Devboard) mit Flipper-UART (`TX` 13 / `RX` 14), `5V` (Pin 1) sowie optionalen Boot-/Reset-Pins.
- Öffne `Apps → GPIO → ESP32 → ESP Flasher`, um Firmware ohne PC direkt von der SD-Karte im Standard- oder `QuickFlash`-Modus zu flashen.
- Kopiere für Marauder auf dem Wi-Fi Devboard die 3 Binaries (`0x1000` Bootloader, `0x8000` Partitionen, `0x10000` Firmware; `Boot App` wird nicht benötigt, während andere ESP-Boards meist alle 4 Dateien nutzen).
- Mit Vorsicht verwenden: Die Flash-Speicher-Offsets sind pro ESP-Chipfamilie fest einprogrammiert.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/0xchocolate/flipperzero-esp-flasher)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/esp_flasher)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/esp_flasher)
- [← Alle Pack-Apps](/de/apps/pack/)
