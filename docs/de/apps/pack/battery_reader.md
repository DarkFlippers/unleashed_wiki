---
title: "I2C BMS Reader"
description: "SBS-Akku-Auslese- und Service-Tool für TI-BQ30/BQ40-Controller."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

SBS-Akku-Auslese- und Service-Tool für TI-BQ30/BQ40-Controller.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/battery_reader.fap` |
| **Autor** | gazirov |
| **Version** | `0.4.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde die SMBus-/I2C-Schnittstelle eines TI-BQ30/BQ40-Smart-Akkus mit Flipper `C0` (Pin 16, SCL), `C1` (Pin 15, SDA) und GND.
- Öffne `Apps → GPIO → I2C BMS Reader`, um SBS-Akkuwerte auszulesen und Service-Operationen auszuführen.

## Pack-Hinweise

SBS-Akku-Auslese-/Service-Tool für TI-BQ30/BQ40-Controller (über I2C).

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/gazirov/battery_reader)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Alle Pack-Apps](/de/apps/pack/)
