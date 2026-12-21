---
title: "Deauther v2"
description: "Funktioniert mit ESP8266 Deauther v2 von @SpacehuhnTech (GitHub)."
pack: extra
category: "GPIO"
appid: "esp8266_wifi_deauther_v2"
lastUpdated: false
original: ["https://github.com/Timmotools/flipperzero_esp8266_deautherv2", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wifi_deauther"]
---
# Deauther v2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_wifi_deauther_v2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Funktioniert mit ESP8266 Deauther v2 von @SpacehuhnTech (GitHub).

![Deauther v2-Screenshot auf dem Flipper Zero](/pack/screens/esp8266_wifi_deauther_v2.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP8266` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP8266/esp8266_wifi_deauther_v2.fap` |
| **Autor** | @Timmotools & @xMasterX |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Timmotools/flipperzero_esp8266_deautherv2" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein NodeMCU/ESP8266 mit originaler SpacehuhnTech-ESP8266-Deauther-v2-Firmware: `G` → `GND`, `VIN` → `5V` (Pin 1), `RX` → `U_TX` (Pin 13), `TX` → `U_RX` (Pin 14).
- Öffne `Apps → GPIO → ESP8266 → Deauther v2`, um WLAN-Ziele zu scannen und Deauther-Befehle direkt vom Flipper auszulösen.
- Es ist kein eigener ESP-Firmware-Fork nötig – reguläre SpacehuhnTech-v2-Binaries funktionieren direkt.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Timmotools/flipperzero_esp8266_deautherv2)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wifi_deauther)
- [← Alle Pack-Apps](/de/apps/pack/)
