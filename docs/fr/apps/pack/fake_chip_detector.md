---
title: "Fake Chip Detector"
description: "Vérifie si un capteur I2C correspond réellement à la puce annoncée avant de le souder."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Vérifie si un capteur I2C correspond réellement à la puce annoncée avant de le souder.

![Capture d'écran de Fake Chip Detector sur Flipper Zero](/pack/screens/fake_chip_detector.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Programmers` |
| **Chemin SD** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Auteur** | hleserg |
| **Version** | `0.13` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/hleserg/flipper-fake-chip-detector" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez votre capteur I2C (`3.3V` uniquement, masse en premier) : broche 8 → `GND`, broche 9 → `3V3`, broche 15 → `SDA`, broche 16 → `SCL` ; `How to wire` affiche le schéma en direct et détecte les pull-ups `SDA` mal câblés sur d'autres broches.
- Ouvrez `Apps → GPIO → Programmers → Fake Chip Detector` et lancez `Scan I2C bus` ou `Scan 1-Wire` pour identifier 82 composants pris en charge par ID de registre et rôle en clair (ex. BMP280 vs BME280, MPU6500 vs MPU9250).
- Exécutez `Live tests` (y compris des tests personnalisés depuis la carte SD) pour vérifier le bon fonctionnement du capteur et générer un rapport de vérification à l'écran.
- Utilisez `UART self-test` et `Settings` pour configurer la vitesse de sondage, les notifications et l'enregistrement automatique des journaux.

## Notes du pack

Lit le registre d'identifiant d'usine d'un capteur I2C pour déterminer s'il s'agit vraiment de la puce vendue.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/hleserg/flipper-fake-chip-detector)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Toutes les applications des packs](/fr/apps/pack/)
