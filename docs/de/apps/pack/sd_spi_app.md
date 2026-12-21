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

![SD SPI-Screenshot auf dem Flipper Zero](/pack/screens/sd_spi_app.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Autor** | Gl1tchub |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Gl1tchub/Flipperzero-SD-SPI" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein externes SD-Breakout mit Flipper-SPI: `9/3.3V`→`+3.3V`, `8/GND`→`GND`, `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CS, `5/B3`→SCK.
- Öffne `Apps → GPIO → SD SPI` und führe nach jedem Einlegen einer Karte `SD Init` aus; prüfe in `SD Status`, dass `R1` `NO ERROR` meldet, bevor du CMD42-Befehle sendest.
- Lege `Password` fest und führe `SD Lock` oder `SD Unlock` aus; `SD Force Erase` entfernt ein unbekanntes Passwort, löscht dabei aber dauerhaft alle Kartendaten.
- Nach dem ersten Speichern liegt das Passwort in `/ext/apps_data/sdspi/pwd.txt` und kann extern bearbeitet werden, um Zeichen außerhalb der Flipper-Tastatur zu nutzen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Alle Pack-Apps](/de/apps/pack/)
