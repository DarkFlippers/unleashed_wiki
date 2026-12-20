---
title: "[BMI/LSM] Air Mouse"
description: "Upravljajte pokazivačem miša naginjanjem Flipper Zero pomoću vanjskog IMU senzora BMI160 ili LSM6DS3 spojenog preko GPIO-a."
pack: extra
category: "GPIO"
appid: "air_mouse"
lastUpdated: false
original: ["https://github.com/ginkage/FlippAirMouse/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse"]
---
# [BMI/LSM] Air Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/air_mouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / VGM</span>
</div>

Upravljajte pokazivačem miša naginjanjem Flipper Zero pomoću vanjskog IMU senzora BMI160 ili LSM6DS3 spojenog preko GPIO-a.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `VGM` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/VGM/air_mouse.fap` |
| **Autor** | ginkage |
| **Verzija** | `1.4` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/air_mouse) |

## Kako koristiti

- Spojite vanjski IMU senzor BMI160 ili LSM6DS3 na I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`), zatim otvorite `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Najprije pokrenite `Calibration` (sprema se u `/ext/apps_data/air_mouse/calibration.data`), zatim odaberite `Bluetooth` ili `USB` za upravljanje pokazivačem naginjanjem.
- Koristite `Clear Bluetooth Pairings` pri uparivanju s novim računalom.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/ginkage/FlippAirMouse/)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Flipper Lab katalog](https://lab.flipper.net/apps/air_mouse)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
