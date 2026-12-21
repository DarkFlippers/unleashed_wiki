---
title: "CFS Tag Writer+"
description: "Lit, écrit et clone les tags NFC de bobines de filament CFS."
pack: extra
category: "NFC"
appid: "cfs_tag_writer_plus"
lastUpdated: false
original: ["https://github.com/BaniMun/cfs-tag-writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus"]
---
# CFS Tag Writer+

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/cfs_tag_writer_plus.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Lit, écrit et clone les tags NFC de bobines de filament CFS.

![Capture d'écran de CFS Tag Writer+ sur Flipper Zero](/pack/screens/cfs_tag_writer_plus.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/cfs_tag_writer_plus.fap` |
| **Auteur** | BaniMun |
| **Version** | `1.5` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/cfs_tag_writer_plus) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/BaniMun/cfs-tag-writer" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → CFS Tag Writer+` et approchez un tag de bobine Creality CFS — ou tout tag `MIFARE Classic 1K` générique inscriptible — du dos du Flipper.
- Utilisez `Reading tags` pour inspecter marque, matériau, couleur, poids, longueur, numéro de série, UID et la charge utile `Raw / Details` de 48 octets en ASCII+hex.
- Utilisez `Writing tags` (`brand → material → color → weight`, avec 240 teintes nommées), `Clone & Edit`, `Dual tag (x2)` (avec invite de changement pour les deux tags de bobine) ou `Erasing`.
- Gérez les tags `.nfc` standard enregistrés et les modèles sous `Saved Tags` et `Template` dans `/ext/apps_data/cfs_tag_writer_plus`.

## Notes du pack

Lit, écrit, clone et efface les tags NFC de bobines de filament CFS : sélecteur de marque/matériau/couleur/poids, bibliothèque de tags enregistrés et modèles de bobines réutilisables.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/BaniMun/cfs-tag-writer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cfs_tag_writer_plus)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/cfs_tag_writer_plus)
- [← Toutes les applications des packs](/fr/apps/pack/)
