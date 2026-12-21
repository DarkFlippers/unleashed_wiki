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

![Snimka zaslona aplikacije Temp sensors reader na Flipper Zero](/pack/screens/unitemp.png)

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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/quen0n/unitemp-flipperzero" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite senzore na `3V3` (`pin 9`) i `GND` (`8`/`11`/`18`): Single/1-Wire `Data` na GPIO (preporučeno `pin 17` `1W`); SPI `MOSI` `A7`/`2`, `MISO` `A6`/`3`, `SCK` `B3`/`5`, `CS` GPIO; ili I2C.
- Otvorite `Apps → GPIO → Sensors → Temp sensors reader`, odaberite `Add a new sensor`, konfigurirajte `Model`, `Name` i pin ili `I2C address`, zatim `Save`.
- Čitajte uživo temperaturu, vlažnost, tlak, CO2, toplinski indeks, rosište i pokazatelje kvalitete okoliša.
- Promijenite mjerne jedinice (`°C`/`°F`, `mmHg`/`inHg`/`kPa`/`hPa`) u `Settings`; spremljeni senzori pohranjuju se u `/ext/unitemp/sensors.cfg`.

## Napomene paketa

DHT11/22, DS18B20, BMP280, HTU21x i drugi.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/quen0n/unitemp-flipperzero)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Flipper Lab katalog](https://lab.flipper.net/apps/unitemp)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
