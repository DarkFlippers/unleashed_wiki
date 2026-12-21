---
title: "[ESP32] Camera Suite"
description: "Kamera-Suite-App für das ESP32-CAM-Modul am Flipper Zero."
pack: base
category: "GPIO"
appid: "camera_suite"
lastUpdated: false
original: ["https://github.com/CodyTolene/Flipper-Zero-Cam", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite"]
---
# [ESP32] Camera Suite

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera_suite.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Kamera-Suite-App für das ESP32-CAM-Modul am Flipper Zero.

![[ESP32] Camera Suite-Screenshot auf dem Flipper Zero](/pack/screens/camera_suite.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/camera_suite.fap` |
| **Autor** | @CodyTolene @Z4urce @leedave @rnadyrshin |
| **Version** | `1.9` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/camera_suite) |

## Verwendung

- Verbinde ein ESP32-CAM-Modul über UART (`TX 13` / `RX 14`) und öffne `Apps → GPIO → ESP32 → [ESP32] Camera Suite`.
- Wähle `Stream Camera to Screen` für die Live-Ansicht oder öffne `Camera Settings`, um `Orientation`, `Dithering Type` und `Flash` anzupassen.
- Konfiguriere Rückmeldungen unter `Application Settings` oder lies `Camera Suite Guide`; aufgenommene `.bmp`-Fotos werden in `/ext/DCIM` gespeichert.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/gpio/esp32)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/CodyTolene/Flipper-Zero-Cam)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/camera_suite)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/camera_suite)
- [← Alle Pack-Apps](/de/apps/pack/)
