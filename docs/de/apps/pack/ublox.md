---
title: "u-blox GPS"
description: "App zum Anzeigen und Protokollieren von Daten aus u-blox-GPS-Modulen über I2C."
pack: extra
category: "GPIO"
appid: "ublox"
lastUpdated: false
original: ["https://github.com/liamhays/ublox", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox"]
---
# u-blox GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ublox.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

App zum Anzeigen und Protokollieren von Daten aus u-blox-GPS-Modulen über I2C.

![u-blox GPS-Screenshot auf dem Flipper Zero](/pack/screens/ublox.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `GPS` |
| **SD-Pfad** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Autor** | liamur |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/ublox) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/liamhays/ublox" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein UBX-v15+-u-blox-GPS (z. B. SAM-M8Q, NEO-M9N, MAX-M10S) über I2C: `3V3` (Rot), `GND` (Schwarz), `C1` `SDA` (Blau) und `C0` `SCL` (Gelb).
- Öffne `Apps → GPIO → GPS → u-blox GPS` und wähle `Data Display` für Live-Telemetrie (`Handheld`-Vollansicht oder großschriftige `Car`-Ansicht in den metrischen/imperialen Flipper-Einheiten).
- Drücke auf der Datenanzeige `Right`, um `.kml`-Track-Logging umzuschalten, oder stelle die Flipper-Uhr im Menü über `Sync Time to GPS`.
- Passe `Refresh Rate`, `Display Mode`, `Platform Model` und `Odo Mode` in der App an (Pinbelegung jederzeit unter `Wiring`).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/liamhays/ublox)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/ublox)
- [← Alle Pack-Apps](/de/apps/pack/)
