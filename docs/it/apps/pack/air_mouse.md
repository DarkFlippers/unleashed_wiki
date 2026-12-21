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

![Screenshot di [BMI/LSM] Air Mouse su Flipper Zero](/pack/screens/air_mouse.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/ginkage/FlippAirMouse" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega una IMU I2C supportata (`BMI160` su `0x69`, `LSM6DS3` su `0x6A` o `LSM6DSO` su `0x6B`) a `C0` (`SCL`), `C1` (`SDA`), `3.3V` e `GND`, poi apri `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Appoggia Flipper fermo in piano, esegui `Calibration` (2 secondi, salvata in `/ext/apps_data/air_mouse/calibration.data`), poi scegli `USB` o `Bluetooth` (`Clear Bluetooth Pairings` per riassociare).
- Tieni Flipper con i pulsanti rivolti verso lo schermo e muovilo in aria per spostare il cursore.
- Controlli: `Up` clic sinistro, `Down` clic destro, `OK` clic centrale e `Left`/`Right` scorrimento.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/ginkage/FlippAirMouse/)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/air_mouse)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
