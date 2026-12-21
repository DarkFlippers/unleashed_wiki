---
title: "[TEA5767] FM Radio"
description: "Syntonise et contrôle un module récepteur radio FM I2C externe TEA5767 depuis le Flipper Zero."
pack: extra
category: "GPIO"
appid: "fmradio_controller"
lastUpdated: false
original: ["https://coolshrimp/flipperzero-firmware-wPlugins/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller"]
---
# [TEA5767] FM Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmradio_controller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Syntonise et contrôle un module récepteur radio FM I2C externe TEA5767 depuis le Flipper Zero.

![Capture d'écran de [TEA5767] FM Radio sur Flipper Zero](/pack/screens/fmradio_controller.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/fmradio_controller.fap` |
| **Auteur** | coolshrimp |
| **Version** | `0.8` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/hangman) |

## Utilisation

- Connectez un module radio FM TEA5767 externe aux broches I2C du Flipper (`C0` SCL / `C1` SDA).
- Ouvrez `Apps → GPIO → [TEA5767] FM Radio`, réglez `Freq (MHz)` et `Volume` dans `Config`, puis sélectionnez `Listen Now`.
- Utilisez `Left`/`Right` pour rechercher la station précédente/suivante, `Up`/`Down` pour changer de préréglage et `OK` pour couper/rétablir le son.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://coolshrimp/flipperzero-firmware-wPlugins/)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Toutes les applications des packs](/fr/apps/pack/)
