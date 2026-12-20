---
title: "[BMI/LSM] Air Mouse"
description: "Controlla il cursore del mouse inclinando Flipper Zero con un sensore IMU esterno BMI160 o LSM6DS3 collegato via GPIO."
pack: extra
category: "GPIO"
appid: "air_mouse"
lastUpdated: false
original: ["https://github.com/ginkage/FlippAirMouse/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse"]
---
# [BMI/LSM] Air Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/air_mouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / VGM</span>
</div>

Controlla il cursore del mouse inclinando Flipper Zero con un sensore IMU esterno BMI160 o LSM6DS3 collegato via GPIO.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `VGM` |
| **Percorso SD** | `/ext/apps/GPIO/VGM/air_mouse.fap` |
| **Autore** | ginkage |
| **Versione** | `1.4` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/air_mouse) |

## Come usarla

- Collega un sensore IMU esterno BMI160 o LSM6DS3 via I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`), poi apri `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Esegui prima `Calibration` (salvata in `/ext/apps_data/air_mouse/calibration.data`), quindi seleziona `Bluetooth` o `USB` per muovere il cursore inclinando Flipper.
- Usa `Clear Bluetooth Pairings` quando devi associare un nuovo host.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/ginkage/FlippAirMouse/)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/air_mouse)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
