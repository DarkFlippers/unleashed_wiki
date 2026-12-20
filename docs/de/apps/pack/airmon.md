---
title: "[PMSx003] Airmon"
description: "Auslesetool für Plantower-PMSx003-Feinstaubsensoren."
pack: extra
category: "GPIO"
appid: "airmon"
lastUpdated: false
original: ["https://github.com/3cky/flipperzero-airmon", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon"]
---
# [PMSx003] Airmon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/airmon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Auslesetool für Plantower-PMSx003-Feinstaubsensoren.

![[PMSx003] Airmon-Screenshot auf dem Flipper Zero](/pack/screens/airmon.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/airmon.fap` |
| **Autor** | 3cky |
| **Version** | `1.4` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/airmon) |

## Verwendung

- Verbinde einen Plantower-PMS5003/PMS7003/PMS9003-Sensor: Flipper Pin 1 (5V) → 5V, Pin 11 → GND, Pin 13 (TX) → Sensor-RX, Pin 14 (RX) → Sensor-TX.
- Öffne `Apps → GPIO → Sensors → [PMSx003] Airmon`, um die 5V-GPIO-Versorgung zu aktivieren und Live-Luftqualitätswerte über UART auszulesen.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/3cky/flipperzero-airmon)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/airmon)
- [← Alle Pack-Apps](/de/apps/pack/)
