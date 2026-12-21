---
title: "Coffee EEPROM"
description: "Čitanje i uređivanje EEPROM memorijskih čipova iz kompatibilnih aparata za espresso i kavu putem GPIO-a."
pack: extra
category: "GPIO"
appid: "coffee_eeprom"
lastUpdated: false
original: ["https://github.com/wh00hw/Coffee-EEPROM-FAP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom"]
---
# Coffee EEPROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coffee_eeprom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Čitanje i uređivanje EEPROM memorijskih čipova iz kompatibilnih aparata za espresso i kavu putem GPIO-a.

![Snimka zaslona aplikacije Coffee EEPROM na Flipper Zero](/pack/screens/coffee_eeprom.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Programmers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Autor** | wh00hw |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/wh00hw/Coffee-EEPROM-FAP" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite EEPROM aparata za kavu na Flipper GPIO: `SDA` → pin 15 (`C1`), `SCL` → pin 16 (`C0`), `VCC` (`3.3V`) → pin 9, `GND` → pin 18, s dva pull-up otpornika od `4.7kΩ` (`SDA`→`VCC` i `SCL`→`VCC`).
- Otvorite `Apps → GPIO → Programmers → Coffee EEPROM` za očitanje trenutačnog stanja kredita pri pokretanju.
- Kontrole: pritisnite `Left` za učitavanje `.bin` dumpa iz pohrane, `Right` za spremanje EEPROM `.bin` kopije u `/ext/apps_data/coffee_eeprom/Dump`, a držite `OK` za ulaz u uređivač kredita.
- U uređivaču kredita tipkama `Left`/`Right` pomičite kursor znamenke, a tipkama `Up`/`Down` postavite vrijednost (`0.01` do `655.35`).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
