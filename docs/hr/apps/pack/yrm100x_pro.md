---
title: "YRM100X_PRO"
description: "Alat za čitanje, pisanje, kloniranje i obradu UHF RFID oznaka."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Alat za čitanje, pisanje, kloniranje i obradu UHF RFID oznaka.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `UHF` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Autor** | @AlexeySmirnov74 |
| **Verzija** | `1.7` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/yrm100x_pro) |

## Kako koristiti

- Spojite UHF RFID modul YRM100X na Flipper UART (`TX` 13 / `RX` 14) i 5V (pin 1).
- Otvorite `Apps → GPIO → UHF → YRM100X_PRO`, podesite `Configure`, zatim pokrenite `Read (Single)`, `Read (Multi)`, `Read Full` ili `Read Forever`.
- Koristite `Get Info Bank on Tag`, `Check TAG Rewritable` i `Saved Dumps` za pisanje, kloniranje, zaključavanje ili uništavanje oznaka; podaci se spremaju u `/ext/apps_data/yrm100x_pro/`.

## Napomene paketa

Alat za čitanje, pisanje, kloniranje, zaključavanje i trajno onemogućavanje (kill) UHF RFID oznaka za modul YRM100X.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Flipper Lab katalog](https://lab.flipper.net/apps/yrm100x_pro)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
