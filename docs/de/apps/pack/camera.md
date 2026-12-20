---
title: "Camera"
description: "Livebild und Fotoaufnahme mit dem ESP32-CAM-Modul."
pack: extra
category: "GPIO"
appid: "camera"
lastUpdated: false
original: ["https://github.com/Z4urce/flipper-camera", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera"]
---
# Camera

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/camera.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Livebild und Fotoaufnahme mit dem ESP32-CAM-Modul.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/camera.fap` |
| **Autor** | Z4urce |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/bt_trigger) |

## Verwendung

- Verbinde ein ESP32-CAM-Modul mit Flipper-UART (`TX` 13 / `RX` 14).
- Öffne `Apps → GPIO → ESP32 → Camera`, um das Live-Bild anzuzeigen und Fotos aufzunehmen.
- Aufgenommene `.bmp`-Bilder werden in `/ext/DCIM` gespeichert.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/Z4urce/flipper-camera)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-camera)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/bt_trigger)
- [← Alle Pack-Apps](/de/apps/pack/)
