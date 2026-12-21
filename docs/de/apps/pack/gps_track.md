---
title: "GPS Track"
description: "GPS-NMEA-Tracker mit Breadcrumb-Navigation."
pack: extra
category: "GPIO"
appid: "gps_track"
lastUpdated: false
original: ["https://github.com/xumbax/GPS-Track", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track"]
---
# GPS Track

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_track.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

GPS-NMEA-Tracker mit Breadcrumb-Navigation.

![GPS Track-Screenshot auf dem Flipper Zero](/pack/screens/gps_track.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `GPS` |
| **SD-Pfad** | `/ext/apps/GPIO/GPS/gps_track.fap` |
| **Autor** | xumbax |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/xumbax/GPS-Track" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein NMEA-0183-GPS-Modul mit Flipper-GPIO: `VCC` → Pin `9` (`3.3V`), `GND` → Pin `11`, GPS `TX` → Pin `14` (`RX`) und optional GPS `RX` → Pin `13` (`TX`).
- Öffne `Apps → GPIO → GPS → GPS Track` für Koordinaten, Geschwindigkeit, Kurs, Höhe, Satelliten und Ortszeit; die LED blinkt rot (kein Signal), blau (Signal, kein Fix) oder grün (Fix).
- Nutze `Breadcrumbs (CRUMBS)` für automatisches Logging (1 Min. nach Fix, dann alle 10 Min. / ≥50 m) und Rückführung per Pfeil + LED (grün <15°, gelb/cyan 15–45°, magenta/blau 45–90°, rot >90°).
- Unterstützt Flächenmessung (bis zu 30 adaptive Eckpunkte in v2.0) oder NMEA-Dump-Diagnose (v1.0); Daten werden unter `/ext/apps_data` gespeichert.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/xumbax/GPS-Track)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Alle Pack-Apps](/de/apps/pack/)
