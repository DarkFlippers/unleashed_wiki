---
title: "u-blox GPS"
description: "Aplikacija za prikaz i zapisivanje podataka s u-blox GPS modula putem I2C sučelja."
pack: extra
category: "GPIO"
appid: "ublox"
lastUpdated: false
original: ["https://github.com/liamhays/ublox", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox"]
---
# u-blox GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ublox.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Aplikacija za prikaz i zapisivanje podataka s u-blox GPS modula putem I2C sučelja.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `GPS` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Autor** | liamur |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/ublox) |

## Kako koristiti

- Otvorite `Apps → GPIO → GPS → u-blox GPS` i provjerite `Wiring` za spajanje u-blox GPS modula na I2C (`C0` SCL / `C1` SDA).
- Odaberite `Data Display` za telemetriju uživo, `Sync Time to GPS` za usklađivanje sata Flippera ili podesite `Refresh Rate`, `Display Mode`, `Platform Model` i `Odo Mode`.
- Snimljeni GPS tragovi spremaju se u `.kml` formatu.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/liamhays/ublox)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Flipper Lab katalog](https://lab.flipper.net/apps/ublox)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
