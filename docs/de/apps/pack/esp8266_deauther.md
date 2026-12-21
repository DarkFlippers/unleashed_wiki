---
title: "[ESP8266] Deauther"
description: "Oberfläche für das DSTIKE-Deauther-Modul auf ESP8266-Basis."
pack: base
category: "GPIO"
appid: "esp8266_deauther"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth"]
---
# [ESP8266] Deauther

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_deauther.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Oberfläche für das DSTIKE-Deauther-Modul auf ESP8266-Basis.

![[ESP8266] Deauther-Screenshot auf dem Flipper Zero](/pack/screens/esp8266_deauther.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP8266` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP8266/esp8266_deauther.fap` |
| **Autor** | @SequoiaSan & @xMasterX |
| **Version** | `1.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein DSTIKE-Deauther-Board oder einen Wemos D1 Mini (mit der zugehörigen ESP8266-`.bin` geflasht) mit Flipper-UART (`TX` 13 / `RX` 14) und `5V` (Pin 1).
- Öffne `Apps → GPIO → ESP8266 → [ESP8266] Deauther`, um WLANs zu scannen und Deauth-Aktionen auszuführen.
- Steuerung: `Up`/`Down` navigieren in Listen (halten für kontinuierliches Scrollen), `OK` wählt aus, `Back` geht eine Menüebene hoch und langes `Back` beendet die App.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/gpio/esp32)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/SequoiaSan/FlipperZero-Wifi-ESP8266-Deauther-Module)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/esp8266_deauth)
- [← Alle Pack-Apps](/de/apps/pack/)
