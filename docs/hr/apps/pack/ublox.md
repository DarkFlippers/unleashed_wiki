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

![Snimka zaslona aplikacije u-blox GPS na Flipper Zero](/pack/screens/ublox.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `GPS` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Autor** | liamur |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/ublox) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/liamhays/ublox" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite u-blox GPS (UBX v15+, npr. SAM-M8Q, NEO-M9N, MAX-M10S) putem I2C-a: `3V3` (crvena), `GND` (crna), `C1` `SDA` (plava) i `C0` `SCL` (žuta).
- Otvorite `Apps → GPIO → GPS → u-blox GPS` i odaberite `Data Display` za telemetriju uživo (`Handheld` potpuni prikaz ili `Car` s velikim fontom, koristeći metričke/imperijalne jedinice Flippera).
- Pritisnite `Right` na zaslonu podataka za uključivanje/isključivanje `.kml` bilježenja trase, ili koristite `Sync Time to GPS` iz izbornika za podešavanje sata Flippera.
- Podesite `Refresh Rate`, `Display Mode`, `Platform Model` i `Odo Mode` u aplikaciji (provjerite `Wiring` u bilo kojem trenutku za raspored pinova).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/liamhays/ublox)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Flipper Lab katalog](https://lab.flipper.net/apps/ublox)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
