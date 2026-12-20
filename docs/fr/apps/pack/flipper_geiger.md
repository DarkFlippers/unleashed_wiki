---
title: "[J305] Geiger Counter"
description: "Fonctionne avec un tube Geiger J305 sur carte externe."
pack: extra
category: "GPIO"
appid: "flipper_geiger"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-geigercounter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger"]
---
# [J305] Geiger Counter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_geiger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Fonctionne avec un tube Geiger J305 sur carte externe.

![Capture d'écran de [J305] Geiger Counter sur Flipper Zero](/pack/screens/flipper_geiger.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/GPIO/Sensors/flipper_geiger.fap` |
| **Auteur** | @nmrr |
| **Version** | `1.5` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/flipper_geiger) |

## Utilisation

- Connectez une carte compteur Geiger J305 externe sur `5V` (broche 1), `GND` et l'entrée d'impulsions `A7` (broche 2).
- Ouvrez `Apps → GPIO → Sensors → [J305] Geiger Counter` pour suivre les comptages en direct ; les journaux horodatés sont enregistrés dans `/ext/geiger-*.csv`.

## Notes du pack

fonctionne avec un module externe !

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/nmrr/flipperzero-geigercounter)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipper_geiger)
- [← Toutes les applications des packs](/fr/apps/pack/)
