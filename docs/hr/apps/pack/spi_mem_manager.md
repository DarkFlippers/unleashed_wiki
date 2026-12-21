---
title: "SPI Mem Manager"
description: "Aplikacija za čitanje i pisanje SPI memorijskih čipova serije 25."
pack: base
category: "GPIO"
appid: "spi_mem_manager"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager"]
---
# SPI Mem Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spi_mem_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Aplikacija za čitanje i pisanje SPI memorijskih čipova serije 25.

![Snimka zaslona aplikacije SPI Mem Manager na Flipper Zero](/pack/screens/spi_mem_manager.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `Programmers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Programmers/spi_mem_manager.fap` |
| **Verzija** | `1.5` |
| **Službeni katalog** | [Službeni (OFW)](https://lab.flipper.net/apps/spi_mem_manager) |

## Kako koristiti

- Otvorite `Apps → GPIO → Programmers → SPI Mem Manager` i provjerite `Wiring` za spajanje flash čipa serije 25 putem SPI-a (`A7`/`A6`/`B3`/`A4`).
- Pokrenite `Read` za spremanje `.bin` kopija u `/ext/spimem` ili odaberite `Erase` za brisanje čipa.
- Otvorite `Saved` kako biste pokrenuli `Write`, `Compare`, pregledali `Info` ili koristili `Delete` na spremljenim `.bin` datotekama.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager)
- [Flipper Lab katalog](https://lab.flipper.net/apps/spi_mem_manager)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
