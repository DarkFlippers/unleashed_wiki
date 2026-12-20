---
title: "[BMI/LSM] Air Mouse"
description: "Contrôlez le curseur de la souris d'un ordinateur en inclinant le Flipper Zero avec un capteur IMU externe BMI160 ou LSM6DS3 sur GPIO."
pack: extra
category: "GPIO"
appid: "air_mouse"
lastUpdated: false
original: ["https://github.com/ginkage/FlippAirMouse/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse"]
---
# [BMI/LSM] Air Mouse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/air_mouse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / VGM</span>
</div>

Contrôlez le curseur de la souris d'un ordinateur en inclinant le Flipper Zero avec un capteur IMU externe BMI160 ou LSM6DS3 sur GPIO.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `VGM` |
| **Chemin SD** | `/ext/apps/GPIO/VGM/air_mouse.fap` |
| **Auteur** | ginkage |
| **Version** | `1.4` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/air_mouse) |

## Utilisation

- Branchez un capteur IMU externe BMI160 ou LSM6DS3 en I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`), puis ouvrez `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Lancez d'abord `Calibration` (enregistrée dans `/ext/apps_data/air_mouse/calibration.data`), puis sélectionnez `Bluetooth` ou `USB` pour guider le curseur par inclinaison.
- Utilisez `Clear Bluetooth Pairings` lors de l'appairage avec un nouvel hôte.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/ginkage/FlippAirMouse/)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/air_mouse)
- [← Toutes les applications des packs](/fr/apps/pack/)
