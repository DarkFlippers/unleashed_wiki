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

![Snimka zaslona aplikacije Z5Flip na Flipper Zero](/pack/screens/z5flip.png)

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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Tobirg/z5flip" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Odspojite 12V napajanje Z-5R kontrolera i spojite njegov 2x4 konektor: `2` (`SDA`)→`C1` (`pin 15`), `6` (`SCL`)→`C0` (`pin 16`), `5` (EEPROM napajanje)→`5V` (`pin 1`), `7`/`8`→`GND` (`pin 18`); pin `1` ostavite nespojen.
- Otvorite `Apps → GPIO → Programmers → Z5Flip` (`Info / connection` prikazuje ožičenje) i pokrenite `Read: controller / file` (automatski sprema `controller_last.bin` ili učitava 4/8 KB `.bin` iz `/ext/apps_data/z5flip/`).
- U `Base` koristite `Add key` (Normal/Master/Blocking/Inactive putem DS1990 iButton, EM4100/H10301 RFID, `.ibtn`/`.rfid` ili 12 heksadecimalnih znamenki) i `Set open time`.
- Koristite `Edit keys list` za filtriranje, promjenu vrsta, brisanje ili izvoz u `/ext/ibutton/` i `/ext/lfrfid/`, zatim `Save to: controller / file / both` (provjereno uz upit za sigurnosnu kopiju) ili `Erase controller`.

## Napomene paketa

Čitanje, uređivanje i pisanje baza ključeva kontrolera pristupa IronLogic Z-5R izravno putem I2C EEPROM-a (24C64/24C32), uvoz/izvoz BaseZ5R `.bin` datoteka te izvoz `.ibtn`/`.rfid` ključeva.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Tobirg/z5flip)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Flipper Lab katalog](https://lab.flipper.net/apps/z5flip)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
