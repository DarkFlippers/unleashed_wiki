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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/nmrr/flipperzero-geigercounter" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez une carte compteur Geiger J305 externe sur `5V` (broche 1), `GND` et l'entrée d'impulsions `A7` (broche 2) ; pontez `A4` sur `A7` pour tester l'application sans carte Geiger.
- Ouvrez `Apps → GPIO → Sensors → [J305] Geiger Counter` pour afficher les comptages en direct, des graphiques à échelle automatique et plusieurs niveaux de zoom ; les journaux horodatés sont enregistrés dans `/ext/geiger-*.csv`.
- Le tube J305 détecte uniquement les rayons bêta et gamma (pas les rayons alpha) ; les valeurs `Sv`/`Rad` utilisent un facteur de conversion gamma de `0.0081` et restent approximatives.

## Notes du pack

fonctionne avec un module externe !

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/nmrr/flipperzero-geigercounter)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipper_geiger)
- [← Toutes les applications des packs](/fr/apps/pack/)
