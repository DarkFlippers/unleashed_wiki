---
title: "SD SPI"
description: "Upravljanje zaključavanjem SD kartica putem SPI sučelja."
pack: extra
category: "GPIO"
appid: "sd_spi_app"
lastUpdated: false
original: ["https://github.com/Gl1tchub/Flipperzero-SD-SPI", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi"]
---
# SD SPI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sd_spi_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Upravljanje zaključavanjem SD kartica putem SPI sučelja.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Autor** | Gl1tchub |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite vanjski SD čitač na Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS).
- Otvorite `Apps → GPIO → SD SPI` i pokrenite `SD Init` ili `SD Status` za provjeru priključene kartice.
- Postavite `Password` i pokrenite `SD Lock`, `SD Unlock` ili `SD Force Erase`; podaci aplikacije spremaju se u `/ext/apps_data/sdspi`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
