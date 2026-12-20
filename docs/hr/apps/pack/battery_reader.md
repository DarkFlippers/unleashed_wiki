---
title: "I2C BMS Reader"
description: "Čitač SBS baterija i servisni alat za kontrolere TI BQ30/BQ40."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Čitač SBS baterija i servisni alat za kontrolere TI BQ30/BQ40.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/battery_reader.fap` |
| **Autor** | gazirov |
| **Verzija** | `0.4.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite SMBus/I2C sučelje pametne baterije TI BQ30/BQ40 na Flipper `C0` (pin 16, SCL), `C1` (pin 15, SDA) i GND.
- Otvorite `Apps → GPIO → I2C BMS Reader` za čitanje SBS pokazatelja baterije i pokretanje servisnih radnji.

## Napomene paketa

Čitač i servisni alat za SBS baterije s kontrolerima TI BQ30/BQ40 (putem I2C).

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/gazirov/battery_reader)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
