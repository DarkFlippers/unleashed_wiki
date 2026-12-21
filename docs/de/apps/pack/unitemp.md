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

![Temp sensors reader-Screenshot auf dem Flipper Zero](/pack/screens/unitemp.png)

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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/quen0n/unitemp-flipperzero" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde Sensoren mit `3V3` (`pin 9`) & `GND` (`8`/`11`/`18`): Single-/1-Wire-`Data` an GPIO (bevorzugt `pin 17` `1W`); SPI `MOSI` `A7`/`2`, `MISO` `A6`/`3`, `SCK` `B3`/`5`, `CS` GPIO; oder I2C.
- Öffne `Apps → GPIO → Sensors → Temp sensors reader`, wähle `Add a new sensor`, konfiguriere `Model`, `Name` sowie Pin oder `I2C address` und drücke `Save`.
- Lies Live-Temperatur, Luftfeuchtigkeit, Druck, CO2, Hitzeindex, Taupunkt und Umweltqualitäts-Indikatoren ab.
- Wechsle Einheiten (`°C`/`°F`, `mmHg`/`inHg`/`kPa`/`hPa`) unter `Settings`; gespeicherte Sensoren liegen in `/ext/unitemp/sensors.cfg`.

## Pack-Hinweise

DHT11/22, DS18B20, BMP280, HTU21x und weitere.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/quen0n/unitemp-flipperzero)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/unitemp)
- [← Alle Pack-Apps](/de/apps/pack/)
