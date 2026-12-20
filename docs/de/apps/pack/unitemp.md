---
title: "Temp sensors reader"
description: "Universelles Auslesetool für Temperatursensoren."
pack: base
category: "GPIO"
appid: "unitemp"
lastUpdated: false
original: ["https://github.com/quen0n/unitemp-flipperzero", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp"]
---
# Temp sensors reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/unitemp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Universelles Auslesetool für Temperatursensoren.

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/unitemp.fap` |
| **Autor** | Quenon |
| **Version** | `2.2` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/unitemp) |

## Verwendung

- Verbinde einen unterstützten digitalen Sensor (DHT11/22, DS18B20, BMP280, HTU21x usw.) über I2C, SPI, 1-Wire oder einen konfigurierbaren GPIO-Pin.
- Öffne `Apps → GPIO → Sensors → Temp sensors reader`, wähle `Add a new sensor`, stelle `Model`, `Name` sowie Pin oder `I2C address` ein und drücke `Save`.
- Ändere Temperatur- und Druckeinheiten unter `Settings`; Sensordefinitionen werden in `/ext/unitemp/sensors.cfg` gespeichert.

## Pack-Hinweise

DHT11/22, DS18B20, BMP280, HTU21x und weitere.

## Bezug & Installation

Im Standard-Build und im e-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/quen0n/unitemp-flipperzero)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/unitemp)
- [← Alle Pack-Apps](/de/apps/pack/)
