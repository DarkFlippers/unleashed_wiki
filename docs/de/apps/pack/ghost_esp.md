---
title: "Ghost ESP"
description: "Begleit-App für die Ghost-ESP-Firmware auf einem externen ESP32-Board: WLAN- und BLE-Scans, Angriffe und Paket-Werkzeuge."
pack: extra
category: "GPIO"
appid: "ghost_esp"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app"]
---
# Ghost ESP

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ghost_esp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Begleit-App für die Ghost-ESP-Firmware auf einem externen ESP32-Board: WLAN- und BLE-Scans, Angriffe und Paket-Werkzeuge.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/ghost_esp.fap` |
| **Autor** | bolknote |
| **Version** | `1.8.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/hangman) |

## Verwendung

- Verbinde ein ESP32-Board mit Ghost-ESP-Firmware über UART (`TX` 13 / `RX` 14) oder LPUART (`C0`/`C1`) sowie bei Bedarf 5V (Pin 1).
- Öffne `Apps → GPIO → ESP32 → Ghost ESP`, um `Network Scan`, `Evil Portal`, `WiFi Connection`, `AirTag`, `Flipper & Skimmer` und `IoT Control` zu nutzen.
- Lege Portal-HTML in `/ext/apps_data/ghost/html` ab; Logs, Mitschnitte und `settings.ini` liegen unter `/ext/apps_data/ghost_esp/`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/hangman)
- [← Alle Pack-Apps](/de/apps/pack/)
