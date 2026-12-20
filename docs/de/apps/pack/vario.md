---
title: "[BME280] Vario"
description: "Variometer zum Gleitschirmfliegen und Wandern mit einem BME280-Drucksensor."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Variometer zum Gleitschirmfliegen und Wandern mit einem BME280-Drucksensor.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Autor** | xumbax |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde einen BME280-Drucksensor über I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`).
- Öffne `Apps → GPIO → Sensors → [BME280] Vario`, um Steig-/Sinkrate und Höhe zu verfolgen; Sitzungslogs werden in `/ext/VarioLog.csv` gespeichert.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/xumbax/flipper-vario)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Alle Pack-Apps](/de/apps/pack/)
