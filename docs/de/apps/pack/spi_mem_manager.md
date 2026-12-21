---
title: "SPI Mem Manager"
description: "Anwendung zum Lesen und Schreiben von SPI-Speicherchips der 25er-Serie."
pack: base
category: "GPIO"
appid: "spi_mem_manager"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager"]
---
# SPI Mem Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spi_mem_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Anwendung zum Lesen und Schreiben von SPI-Speicherchips der 25er-Serie.

![SPI Mem Manager-Screenshot auf dem Flipper Zero](/pack/screens/spi_mem_manager.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/spi_mem_manager.fap` |
| **Version** | `1.5` |
| **Offizieller Katalog** | [Offiziell (OFW)](https://lab.flipper.net/apps/spi_mem_manager) |

## Verwendung

- Öffne `Apps → GPIO → Programmers → SPI Mem Manager` und prüfe `Wiring`, um einen Flash-Chip der 25er-Serie über SPI (`A7`/`A6`/`B3`/`A4`) anzuschließen.
- Starte `Read`, um `.bin`-Dumps in `/ext/spimem` zu speichern, oder wähle `Erase` zum Löschen des Chips.
- Öffne `Saved`, um gespeicherte `.bin`-Dateien mit `Write`, `Compare`, `Info` oder `Delete` zu verwalten.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/spi_mem_manager)
- [← Alle Pack-Apps](/de/apps/pack/)
