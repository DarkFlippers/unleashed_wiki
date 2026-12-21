---
title: "[NMEA] GPS"
description: "Arbeitet mit GPS-Modulen über UART mittels NMEA-Protokoll."
pack: base
category: "GPIO"
appid: "gps_nmea"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-gps", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart"]
---
# [NMEA] GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_nmea.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Arbeitet mit GPS-Modulen über UART mittels NMEA-Protokoll.

![[NMEA] GPS-Screenshot auf dem Flipper Zero](/pack/screens/gps_nmea.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `GPS` |
| **SD-Pfad** | `/ext/apps/GPIO/GPS/gps_nmea.fap` |
| **Autor** | @ezod & @xMasterX |
| **Version** | `1.5` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/gps_nmea) |

## Verwendung

- Verbinde ein NMEA-0183-GPS-Modul mit `3.3V` (Pin 9), `GND` (Pin 11), `TX` (Pin 13) und `RX` (Pin 14) und öffne `Apps → GPIO → GPS → [NMEA] GPS`.
- Halte `Up` gedrückt, um Baudraten durchzuschalten (`4800`–`115200`, Standard `9600`), und halte `Right` gedrückt, um zwischen Knoten und km/h zu wechseln.
- Drücke `OK`, um die Dauerbeleuchtung umzuschalten, und halte `Back` zum Beenden gedrückt.

## Pack-Hinweise

Funktioniert mit `NMEA 0183`-Modulen über UART (Pins 13TX, 14RX, GND am Flipper).

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/gpio/gps)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/ezod/flipperzero-gps)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/gps_nmea_uart)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/gps_nmea)
- [← Alle Pack-Apps](/de/apps/pack/)
