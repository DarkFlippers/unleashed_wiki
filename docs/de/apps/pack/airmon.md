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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/3cky/flipperzero-airmon" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde einen Plantower-Sensor (`PMS5003`/`PMS7003`/`PMS9003`): Flipper Pin 1 (`5V`) → Sensor Pin 1 (`5V`), Pin 11 (`GND`) → Pin 2 (`GND`), Pin 13 (`TX`) → Pin 4 (`RX`), Pin 14 (`RX`) → Pin 5 (`TX`).
- Öffne `Apps → GPIO → Sensors → [PMSx003] Airmon`, um die 5V-GPIO-Versorgung zu aktivieren und Live-PM1.0/PM2.5/PM10-Werte sowie den berechneten AQI zu überwachen.
- Drücke `Left`/`Right`, um zwischen PM- und AQI-Ansicht zu wechseln; die Flipper-LED blinkt bei jeder Messung in der zum aktuellen AQI passenden Farbe.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/3cky/flipperzero-airmon)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/airmon)
- [← Alle Pack-Apps](/de/apps/pack/)
