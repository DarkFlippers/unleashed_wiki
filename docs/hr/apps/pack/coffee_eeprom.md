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

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Programmers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Autor** | wh00hw |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite ciljni EEPROM čip aparata za kavu na Flipper I2C pinove (`C0` SCL / `C1` SDA).
- Otvorite `Apps → GPIO → Programmers → Coffee EEPROM` za čitanje, izmjenu i zapisivanje sadržaja čipa.
- EEPROM `.bin` kopije spremaju se u `/ext/apps_data/coffee_eeprom/Dump`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
