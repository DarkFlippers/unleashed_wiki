---
title: "MQ-3 Alcometer"
description: "Alkoholtester mit MQ-3-Sensor, dynamischer Nullpunktkalibrierung und Alkoholpegel-Skala."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Alkoholtester mit MQ-3-Sensor, dynamischer Nullpunktkalibrierung und Alkoholpegel-Skala.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Autor** | Serjantlk |
| **Version** | `1.0.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde ein externes MQ-3-Alkoholsensor-Modul mit Flipper 5V (Pin 1), GND und GPIO (`A7` Pin 2 / `C3` Pin 7).
- Öffne `Apps → GPIO → Sensors → MQ-3 Alcometer`, warte die dynamische Nullkalibrierung ab und prüfe Atemwerte anhand der Skala.
- Messwerte werden in `/ext/apps_data/alcohol_sensor/measuring.log` protokolliert.

## Pack-Hinweise

Alkoholtester, funktioniert mit externem MQ-3-Alkoholsensormodul.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/serjantlk/MQ-3-Alcometer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Alle Pack-Apps](/de/apps/pack/)
