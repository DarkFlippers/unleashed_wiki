---
title: "[MH-Z19] CO2 sensor"
description: "Očitava koncentraciju CO2 u stvarnom vremenu (u ppm) s infracrvenog senzora plina MH-Z19 / MH-Z19B putem UART-a."
pack: extra
category: "GPIO"
appid: "mh_z19"
lastUpdated: false
original: ["https://github.com/meshchaninov/flipper-zero-mh-z19", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19"]
---
# [MH-Z19] CO2 sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mh_z19.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Očitava koncentraciju CO2 u stvarnom vremenu (u ppm) s infracrvenog senzora plina MH-Z19 / MH-Z19B putem UART-a.

![Snimka zaslona aplikacije [MH-Z19] CO2 sensor na Flipper Zero](/pack/screens/mh_z19.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Sensors/mh_z19.fap` |
| **Autor** | meshchaninov |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/mh_z19) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/meshchaninov/flipper-zero-mh-z19" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite CO2 senzor MH-Z19 ili MH-Z19B na Flipper GPIO: `5V` (pin 1) → `5V`, `GND` (pin 8) → `GND` i `A6` (pin 3) → `PWM`.
- Otvorite `Apps → GPIO → Sensors → [MH-Z19] CO2 sensor` za očitanje koncentracije CO2 u ppm u stvarnom vremenu na zaslonu.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/meshchaninov/flipper-zero-mh-z19)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19)
- [Flipper Lab katalog](https://lab.flipper.net/apps/mh_z19)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
