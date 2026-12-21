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

![Capture d'écran de [BMI/LSM] Air Mouse sur Flipper Zero](/pack/screens/air_mouse.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/ginkage/FlippAirMouse" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez une centrale inertielle I2C prise en charge (`BMI160` en `0x69`, `LSM6DS3` en `0x6A` ou `LSM6DSO` en `0x6B`) sur `C0` (`SCL`), `C1` (`SDA`), `3.3V` et `GND`, puis ouvrez `Apps → GPIO → VGM → [BMI/LSM] Air Mouse`.
- Posez le Flipper à plat et immobile, lancez `Calibration` (2 secondes, enregistré dans `/ext/apps_data/air_mouse/calibration.data`), puis choisissez `USB` ou `Bluetooth` (`Clear Bluetooth Pairings` pour réappairer).
- Tenez le Flipper boutons vers l'écran et agitez-le pour déplacer le curseur.
- Commandes : `Up` clic gauche, `Down` clic droit, `OK` clic central, et `Left`/`Right` pour défiler.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/ginkage/FlippAirMouse/)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/airmouse)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/air_mouse)
- [← Toutes les applications des packs](/fr/apps/pack/)
