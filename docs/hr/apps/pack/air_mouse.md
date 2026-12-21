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

![Snimka zaslona aplikacije [BMI/LSM] Air Mouse na Flipper Zero](/pack/screens/air_mouse.png)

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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/ginkage/FlippAirMouse" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite podržani I2C IMU (`BMI160` na `0x69`, `LSM6DS3` na `0x6A` ili `LSM6DSO` na `0x6B`) na `C0` (`SCL`), `C1` (`SDA`), `3.3V` i `GND`, zatim otvorite `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Položite Flipper ravno i mirno, pokrenite `Calibration` (2 sekunde, sprema se u `/ext/apps_data/air_mouse/calibration.data`), zatim odaberite `USB` ili `Bluetooth` (`Clear Bluetooth Pairings` za ponovno uparivanje).
- Držite Flipper s tipkama okrenutim prema zaslonu i pomičite ga u zraku za upravljanje pokazivačem.
- Kontrole: `Up` za lijevi klik, `Down` za desni klik, `OK` za srednji klik, a `Left`/`Right` za pomicanje (scroll).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/ginkage/FlippAirMouse/)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Flipper Lab katalog](https://lab.flipper.net/apps/air_mouse)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
