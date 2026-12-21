---
title: "Nearby Files"
description: "GPS-gestützter Dateibrowser, der Dateien nach Entfernung zu deinem aktuellen Standort sortiert anzeigt."
pack: base
category: "GPIO"
appid: "nearby_files"
lastUpdated: false
original: ["https://github.com/Stichoza/flipper-nearby-files", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files"]
---
# Nearby Files

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nearby_files.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

GPS-gestützter Dateibrowser, der Dateien nach Entfernung zu deinem aktuellen Standort sortiert anzeigt.

![Nearby Files-Screenshot auf dem Flipper Zero](/pack/screens/nearby_files.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `GPS` |
| **SD-Pfad** | `/ext/apps/GPIO/GPS/nearby_files.fap` |
| **Autor** | Stichoza |
| **Version** | `1.8` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/nearby_files) |

## Verwendung

- Öffne `Apps → GPIO → GPS → Nearby Files` und wähle `UART module (NMEA)` oder `Companion app (RPC)` samt passender Baudrate.
- Für UART-GPS: verbinde `3.3V` (Pin 9), `GND` (Pin 11), `TX 13` mit GPS-RX und `RX 14` mit GPS-TX (stelle `Listen UART` bei Instabilität auf `None`).
- Durchsuche georeferenzierte `.sub`-, `.nfc`-, `.rfid`- und `.ibtn`-Dateien nach Entfernung sortiert und starte Einträge per Klick direkt in ihrer nativen App.

## Pack-Hinweise

Mit Option zum Hinzufügen zu Dateien und GPS-Baudrate-Einstellungen.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/apps/nearby-files)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Stichoza/flipper-nearby-files)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/nearby_files)
- [← Alle Pack-Apps](/de/apps/pack/)
