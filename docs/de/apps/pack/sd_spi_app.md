---
title: "SD SPI"
description: "Verwaltung der SD-SPI-Sperre."
pack: extra
category: "GPIO"
appid: "sd_spi_app"
lastUpdated: false
original: ["https://github.com/Gl1tchub/Flipperzero-SD-SPI", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi"]
---
# SD SPI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sd_spi_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Verwaltung der SD-SPI-Sperre.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Autor** | Gl1tchub |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde ein externes SD-Karten-Breakout mit Flipper-SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS).
- Öffne `Apps → GPIO → SD SPI` und führe `SD Init` oder `SD Status` aus, um die angeschlossene Karte zu prüfen.
- Konfiguriere `Password` und führe `SD Lock`, `SD Unlock` oder `SD Force Erase` aus; App-Daten werden in `/ext/apps_data/sdspi` gespeichert.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Alle Pack-Apps](/de/apps/pack/)
