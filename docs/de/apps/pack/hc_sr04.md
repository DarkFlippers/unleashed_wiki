---
title: "[HC-SR] Dist. Sensor"
description: "Auslese-App für den Ultraschall-Abstandssensor HC-SR(04)."
pack: base
category: "GPIO"
appid: "hc_sr04"
lastUpdated: false
original: ["https://github.com/Sanqui/flipperzero-firmware/tree/hc_sr04", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/hc_sr04"]
---
# [HC-SR] Dist. Sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hc_sr04.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Auslese-App für den Ultraschall-Abstandssensor HC-SR(04).

![[HC-SR] Dist. Sensor-Screenshot auf dem Flipper Zero](/pack/screens/hc_sr04.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/hc_sr04.fap` |
| **Autor** | @xMasterX (first implementation by @Sanqui) |
| **Version** | `1.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde einen HC-SR04-Ultraschallsensor mit `5V` (Pin 1), `GND`, `TX` (Pin 13) und `RX` (Pin 14).
- Öffne `Apps → GPIO → Sensors → [HC-SR] Dist. Sensor`, um Live-Abstandsmessungen auf dem Display abzulesen.

## Pack-Hinweise

(Original von Sanqui) – Anschluss -> (5V -> VCC) / (GND -> GND) / (13\.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Sanqui/flipperzero-firmware/tree/hc_sr04)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/hc_sr04)
- [← Alle Pack-Apps](/de/apps/pack/)
