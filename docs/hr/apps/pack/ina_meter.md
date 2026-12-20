---
title: "[INA2xx] INA Meter"
description: "Aplikacija za očitavanje senzora TI INAxxx."
pack: extra
category: "GPIO"
appid: "ina_meter"
lastUpdated: false
original: ["https://github.com/cepetr/flipper-tina", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina"]
---
# [INA2xx] INA Meter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ina_meter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Aplikacija za očitavanje senzora TI INAxxx.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Sensors/ina_meter.fap` |
| **Autor** | cepetr |
| **Verzija** | `0.8` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/ina_meter) |

## Kako koristiti

- Otvorite `Apps → GPIO → Sensors → [INA2xx] INA Meter` i provjerite `Wiring info` za spajanje TI INA2xx senzora putem I2C-a (`C0` SCL / `C1` SDA).
- Konfigurirajte `Sensor Type`, `I2C Address`, `Shunt Resistor`, `V Precision`, `I Precision` i `Averaging` (spremljeno u `/ext/apps_data/ina_meter/config.ini`).
- Pratite mjerenja napona, struje i snage uživo na zaslonu.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/cepetr/flipper-tina)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Flipper Lab katalog](https://lab.flipper.net/apps/ina_meter)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
