---
title: "Z5Flip"
description: "Z5Flip: uređivač baze ključeva za IronLogic Z-5R."
pack: extra
category: "GPIO"
appid: "z5flip"
lastUpdated: false
original: ["https://github.com/Tobirg/z5flip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip"]
---
# Z5Flip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/z5flip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Z5Flip: uređivač baze ključeva za IronLogic Z-5R.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Programmers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Programmers/z5flip.fap` |
| **Autor** | Tobirg |
| **Verzija** | `1.0` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/z5flip) |

## Kako koristiti

- Spojite I2C EEPROM IronLogic Z-5R (24C64/24C32) na Flipper `C0` (pin 16, SCL) i `C1` (pin 15, SDA).
- Otvorite `Apps → GPIO → Programmers → Z5Flip` za čitanje, uređivanje, označavanje, brisanje i zapisivanje unosa baze ključeva.
- Uvozite ili izvozite BaseZ5R `.bin` datoteke u `/ext/apps_data/z5flip`, ili izvezite ključeve kao `.ibtn` (`/ext/ibutton`) i `.rfid` (`/ext/lfrfid`).

## Napomene paketa

Čitanje, uređivanje i pisanje baza ključeva kontrolera pristupa IronLogic Z-5R izravno putem I2C EEPROM-a (24C64/24C32), uvoz/izvoz BaseZ5R `.bin` datoteka te izvoz `.ibtn`/`.rfid` ključeva.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/Tobirg/z5flip)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Flipper Lab katalog](https://lab.flipper.net/apps/z5flip)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
