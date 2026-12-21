---
title: "IR RAW Edit"
description: "Ouvrez un signal infrarouge .ir, visualisez sa forme d'onde, choisissez le début et la fin avec les flèches et enregistrez uniquement la partie découpée en signal RAW."
pack: extra
category: "Infrared"
appid: "ir_raw_edit"
lastUpdated: false
original: ["https://github.com/Lechnio/IR-RAW-Edit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit"]
---
# IR RAW Edit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_raw_edit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Infrarouge</span>
</div>

Ouvrez un signal infrarouge .ir, visualisez sa forme d'onde, choisissez le début et la fin avec les flèches et enregistrez uniquement la partie découpée en signal RAW.

![Capture d'écran de IR RAW Edit sur Flipper Zero](/pack/screens/ir_raw_edit.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Chemin SD** | `/ext/apps/Infrared/ir_raw_edit.fap` |
| **Auteur** | Lechnio |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/ir_raw_edit) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Lechnio/IR-RAW-Edit" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Infrared → IR RAW Edit` et choisissez `Select .ir file` depuis `/ext/infrared` ou `Merge .ir signals` (analyse/édition uniquement — n'émet jamais d'IR).
- Localise automatiquement la plus longue trame propre avec les marqueurs `A`/`B`, en passant de la vue enveloppe (densité de fronts) à la vraie vue signal carré sous ~`40 ms` de zoom, avec bandeau d'aperçu en haut.
- Maintenez `OK` pour le menu d'actions afin de `Save` la tranche A..B dans un nouveau `.ir`, `Decode` les trames via les décodeurs du firmware, couper des segments centraux ou annuler.
- Configurez `Normalize jitter`, `Merge gap` et `Repeat` dans `Config`, ou fusionnez des boutons issus de plusieurs fichiers `.ir` en un seul signal RAW lisible.

## Notes du pack

Rogne, coupe, annule et fusionne des signaux .ir enregistrés, normalise la gigue, décode la sélection et l'enregistre en brut ou décodé.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Lechnio/IR-RAW-Edit)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/ir_raw_edit)
- [← Toutes les applications des packs](/fr/apps/pack/)
