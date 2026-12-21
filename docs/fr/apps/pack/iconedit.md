---
title: "IconEdit"
description: "Dessinez et modifiez des icônes pixel art 1 bit directement sur le Flipper Zero et enregistrez-les sur la carte SD."
pack: extra
category: "Tools"
appid: "iconedit"
lastUpdated: false
original: ["https://github.com/rdefeo/iconedit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit"]
---
# IconEdit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iconedit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Outils / Editors</span>
</div>

Dessinez et modifiez des icônes pixel art 1 bit directement sur le Flipper Zero et enregistrez-les sur la carte SD.

![Capture d'écran de IconEdit sur Flipper Zero](/pack/screens/iconedit.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Outils |
| **Sous-dossier** | `Editors` |
| **Chemin SD** | `/ext/apps/Tools/Editors/iconedit.fap` |
| **Auteur** | Roberto De Feo |
| **Version** | `0.7.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/iconedit) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/rdefeo/iconedit" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → Editors → IconEdit` pour créer ou éditer des icônes 1 bit statiques ou animées jusqu'à `128×64` (canevas défilable au-delà de 32 px) avec pixels, lignes, cercles et rectangles.
- Gérez les images d'animation (insérer, dupliquer, supprimer, cadence) et prévisualisez avec lecture/pause, zoom et avance image par image.
- Ouvrez des fichiers `.png` ou `.bmx` et enregistrez en `.png`, `.c` multi-images, `.bmx` ou `.xbm` dans `/ext/apps_data/iconedit/` (les animations exportent des `.png`/`.xbm` numérotés dans un sous-dossier).
- Envoyez les sorties d'icônes `.c` directement à votre PC en USB (ou recevez des `.png`/`.bmx` binaires via l'outil Python du dépôt) sans retirer la carte SD.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/rdefeo/iconedit)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iconedit)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/iconedit)
- [← Toutes les applications des packs](/fr/apps/pack/)
