---
title: "UHF Expansion"
description: "Čitač za inventuru UHF RFID oznaka putem GPIO UART sučelja."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Čitač za inventuru UHF RFID oznaka putem GPIO UART sučelja.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `UHF` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Autor** | MTools Tec |
| **Verzija** | `1.9` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/uhf_expansion) |

## Kako koristiti

- Spojite MTools UHF proširnu ploču na Flipper UART (`TX` 13 / `RX` 14) te upravljačke pinove `A7` (pin 2) i `C0` (pin 16).
- Otvorite `Apps → GPIO → UHF → UHF Expansion` za inventurno skeniranje, filtriranje EPC-ova, čitanje/pisanje memorije oznaka i odabir regionalnih postavki (FCC, ETSI, CHN, prilagođeno).
- Spremljene biblioteke oznaka čuvaju se u `/ext/apps_data/uhf_expansion/`.

## Napomene paketa

Inventura UHF RFID oznaka, čitanje/pisanje memorije oznake, EPC filtriranje, regionalne/frekvencijske postavke (FCC, ETSI, CHN, prilagođeno) i biblioteka spremljenih oznaka za MTools UHF proširenu ploču.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/mtoolstec/fz-uhf-expansion)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Flipper Lab katalog](https://lab.flipper.net/apps/uhf_expansion)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
