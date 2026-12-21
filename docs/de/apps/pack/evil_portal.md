---
title: "Evil Portal"
description: "Erstellt einen Evil-Captive-Portal-WLAN-Access-Point."
pack: extra
category: "GPIO"
appid: "evil_portal"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_evil_portal"]
---
# Evil Portal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/evil_portal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Erstellt einen Evil-Captive-Portal-WLAN-Access-Point.

![Evil Portal-Screenshot auf dem Flipper Zero](/pack/screens/evil_portal.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/evil_portal.fap` |
| **Autor** | bigbrodude6119 |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/hangman) |

## Verwendung

- Verbinde ein für Evil Portal geflashtes ESP32-Board über UART (`TX` 13 / `RX` 14) und 5V (Pin 1).
- Lege Portal-HTML- und Konfigurationsdateien in `/ext/apps_data/evil_portal` ab.
- Öffne `Apps → GPIO → ESP32 → Evil Portal`, um den Captive-Portal-AP zu starten und erfasste Eingaben zu beobachten.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_evil_portal)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/hangman)
- [← Alle Pack-Apps](/de/apps/pack/)
