---
title: "Tesla Mod"
description: "Alat za Tesla CAN sabirnicu — zaobilaženje regionalnog ograničenja za FSD, uklanjanje upozorenja za volan (nag killer), BMS nadzorna ploča i više. Zahtijeva CAN dodatak."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Alat za Tesla CAN sabirnicu — zaobilaženje regionalnog ograničenja za FSD, uklanjanje upozorenja za volan (nag killer), BMS nadzorna ploča i više. Zahtijeva CAN dodatak.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Autor** | hypery11 |
| **Verzija** | `2.16.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite CAN Add-On ploču na Flipper GPIO (`A4`, `A6`, `A7`, `B3`) i povežite se na CAN sabirnicu vozila.
- Otvorite `Apps → GPIO → Tesla Mod`, odaberite `HW3` ili `HW4 (FSD V14)` i koristite BMS nadzornu ploču ili prekidače vozila (`Hazard Lights`, `Auto Wipers Off` itd.).
- Snimke (`.bin`, `.json`) spremaju se u `/ext/apps_data/tesla_mod/captures`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/hypery11/flipper-tesla-fsd)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
