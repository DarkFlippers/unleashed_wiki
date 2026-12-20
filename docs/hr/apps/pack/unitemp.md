---
title: "Temp sensors reader"
description: "Univerzalni čitač senzora temperature."
pack: base
category: "GPIO"
appid: "unitemp"
lastUpdated: false
original: ["https://github.com/quen0n/unitemp-flipperzero", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp"]
---
# Temp sensors reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/unitemp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Univerzalni čitač senzora temperature.

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Sensors/unitemp.fap` |
| **Autor** | Quenon |
| **Verzija** | `2.2` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/unitemp) |

## Kako koristiti

- Povežite podržani digitalni senzor (DHT11/22, DS18B20, BMP280, HTU21x itd.) putem I2C, SPI, 1-Wire ili podesivog GPIO pina.
- Otvorite `Apps → GPIO → Sensors → Temp sensors reader`, odaberite `Add a new sensor`, postavite `Model`, `Name` i pin ili `I2C address`, zatim `Save`.
- Promijenite mjerne jedinice temperature i tlaka u `Settings`; definicije senzora spremaju se u `/ext/unitemp/sensors.cfg`.

## Napomene paketa

DHT11/22, DS18B20, BMP280, HTU21x i drugi.

## Kako preuzeti

Predinstalirano u zadanoj Unleashed inačici i e inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/quen0n/unitemp-flipperzero)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Flipper Lab katalog](https://lab.flipper.net/apps/unitemp)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
