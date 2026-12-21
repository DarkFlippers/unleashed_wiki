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

![[BME280] Vario-Screenshot auf dem Flipper Zero](/pack/screens/vario.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Autor** | xumbax |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/xumbax/flipper-vario" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde einen BME280 oder BMP280 über I2C (erkennt automatisch `0x76`/`0x77`): `pin 9` (`3.3V`)→`VCC`, `pin 11`→`GND`, `pin 16` (`C0`)→`SCL`, `pin 15` (`C1`)→`SDA`.
- Öffne `Apps → GPIO → Sensors → [BME280] Vario`, um Höhe, Kalman-gefilterte Steig-/Sinkrate (`±5 m/s`-Balken & ~228-s-Graph), Temperatur und Luftdruck anzuzeigen.
- Im Hauptbildschirm schaltet `Up` den Ton um (`M` = stumm), `Down` die Dauerbeleuchtung, `OK` öffnet das Menü und `Back` beendet.
- Korrigiere die Höhe im Menü über `Correct Alt.` (`Up`/`Down` ±10 m, `OK` zum Übernehmen); `/ext/VarioLog.csv` loggt alle 30 s und wird bei jedem Start zurückgesetzt.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/xumbax/flipper-vario)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Alle Pack-Apps](/de/apps/pack/)
