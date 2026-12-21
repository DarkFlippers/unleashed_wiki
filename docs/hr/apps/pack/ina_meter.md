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

![Snimka zaslona aplikacije [INA2xx] INA Meter na Flipper Zero](/pack/screens/ina_meter.png)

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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/cepetr/flipper-tina" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite TI I2C senzor `INA219`, `INA226` ili `INA228` na `C0` (`SCL`, pin 16) i `C1` (`SDA`, pin 15) (provjerite `Wiring info` u aplikaciji).
- Otvorite `Apps → GPIO → Sensors → [INA2xx] INA Meter`; pritisnite `Left` za postavke (`Sensor Type`, `I2C Address`, `Shunt`, `V/I Precision`, `Averaging` u `/ext/apps_data/ina_meter/config.ini`) i `Back` za mjerač.
- Dugo pritisnite `Down` na zaslonu mjerača za brzo prebacivanje između dvije vrijednosti shunt otpornika bez ponovnog ulaska u postavke.
- Odaberite predloške preciznosti `Low`/`Medium`/`High`/`Max` (`Averaging` `256`/`1024` na INA226/INA228) i snimajte vremenski označene CSV zapise u `/ext/apps_data/ina_meter/logs/`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/cepetr/flipper-tina)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Flipper Lab katalog](https://lab.flipper.net/apps/ina_meter)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
