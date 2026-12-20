---
title: "[BME280] Vario"
description: "Variometar za paragliding i planinarenje pomoću senzora tlaka BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Variometar za paragliding i planinarenje pomoću senzora tlaka BME280.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Autor** | xumbax |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Povežite senzor tlaka BME280 putem I2C-a (`C0` SCL, `C1` SDA, `3.3V`, `GND`).
- Otvorite `Apps → GPIO → Sensors → [BME280] Vario` za praćenje brzine penjanja/poniranja i visine; zapisi sesije spremaju se u `/ext/VarioLog.csv`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/xumbax/flipper-vario)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
