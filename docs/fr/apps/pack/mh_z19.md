---
title: "[MH-Z19] CO2 sensor"
description: "Lit la concentration de CO2 en temps réel (en ppm) depuis un capteur de gaz infrarouge MH-Z19 / MH-Z19B via UART."
pack: extra
category: "GPIO"
appid: "mh_z19"
lastUpdated: false
original: ["https://github.com/meshchaninov/flipper-zero-mh-z19", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19"]
---
# [MH-Z19] CO2 sensor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mh_z19.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lit la concentration de CO2 en temps réel (en ppm) depuis un capteur de gaz infrarouge MH-Z19 / MH-Z19B via UART.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/mh_z19.fap` |
| **Auteur** | meshchaninov |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/mh_z19) |

## Utilisation

- Branchez un capteur de CO2 MH-Z19 ou MH-Z19B sur `5V` (broche 1), `GND` et la broche de données `A6` (broche 3).
- Ouvrez `Apps → GPIO → Sensors → [MH-Z19] CO2 sensor` pour lire la concentration de CO2 en temps réel (en ppm) à l'écran.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/meshchaninov/flipper-zero-mh-z19)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mh_z19)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/mh_z19)
- [← Toutes les applications des packs](/fr/apps/pack/)
