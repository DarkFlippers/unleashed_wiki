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

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `GPS` |
| **SD-Pfad** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Autor** | liamur |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/ublox) |

## Verwendung

- Öffne `Apps → GPIO → GPS → u-blox GPS` und prüfe `Wiring`, um ein u-blox-GPS-Modul über I2C (`C0` SCL / `C1` SDA) anzuschließen.
- Wähle `Data Display` für Live-Telemetrie, `Sync Time to GPS` zum Synchronisieren der Flipper-Uhr oder stelle `Refresh Rate`, `Display Mode`, `Platform Model` und `Odo Mode` ein.
- Aufgezeichnete GPS-Tracks werden im `.kml`-Format gespeichert.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/liamhays/ublox)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/ublox)
- [← Alle Pack-Apps](/de/apps/pack/)
