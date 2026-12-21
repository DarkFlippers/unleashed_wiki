---
title: "[WiFi] Scanner"
description: "Oberfläche für ein Wi-Fi-Scanner-Modul auf ESP8266-Basis."
pack: base
category: "GPIO"
appid: "wifi_scanner"
lastUpdated: false
original: ["https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner"]
---
# [WiFi] Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wifi_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Oberfläche für ein Wi-Fi-Scanner-Modul auf ESP8266-Basis.

![[WiFi] Scanner-Screenshot auf dem Flipper Zero](/pack/screens/wifi_scanner.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/wifi_scanner.fap` |
| **Autor** | @SequoiaSan & @xMasterX |
| **Version** | `1.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein ESP8266 (z. B. Wemos D1 Mini, empfohlen) oder ESP32 mit WiFi-Scanner-Firmware über UART (`TX` Pin 13 / `RX` Pin 14) und `5V` (`pin 1`).
- Öffne `Apps → GPIO → ESP32 → [WiFi] Scanner` und durchsuche mit `Up`/`Down` die Scanliste der Access Points in der Nähe.
- Drücke kurz `OK` für den Monitor-Modus zum Orten eines bestimmten APs, halte `OK` zum erneuten Scannen oder drücke `Back` zum Beenden.
- Halte im Monitor-Modus `OK` zum erneuten Scannen, drücke kurz `Back` für die Scanliste oder halte `Back` zum Beenden.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/gpio/esp32)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/SequoiaSan/FlipperZero-WiFi-Scanner_Module)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/wifi_scanner)
- [← Alle Pack-Apps](/de/apps/pack/)
