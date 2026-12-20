---
title: "[INA2xx] INA Meter"
description: "Anwendung zum Auslesen von TI-INAxxx-Sensoren."
pack: extra
category: "GPIO"
appid: "ina_meter"
lastUpdated: false
original: ["https://github.com/cepetr/flipper-tina", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina"]
---
# [INA2xx] INA Meter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ina_meter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Anwendung zum Auslesen von TI-INAxxx-Sensoren.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/ina_meter.fap` |
| **Autor** | cepetr |
| **Version** | `0.8` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/ina_meter) |

## Verwendung

- Öffne `Apps → GPIO → Sensors → [INA2xx] INA Meter` und prüfe `Wiring info`, um deinen TI-INA2xx-Sensor über I2C (`C0` SCL / `C1` SDA) anzuschließen.
- Konfiguriere `Sensor Type`, `I2C Address`, `Shunt Resistor`, `V Precision`, `I Precision` und `Averaging` (gespeichert in `/ext/apps_data/ina_meter/config.ini`).
- Verfolge Live-Messwerte für Spannung, Strom und Leistung auf dem Display.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/cepetr/flipper-tina)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/ina_meter)
- [← Alle Pack-Apps](/de/apps/pack/)
