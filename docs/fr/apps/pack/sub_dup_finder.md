---
title: "Sub Duplicate Finder"
description: "Identifie et nettoie les fichiers .sub en double sur le stockage."
pack: extra
category: "Sub-GHz"
appid: "sub_dup_finder"
lastUpdated: false
original: ["https://github.com/Endika/flipper-sub-dup", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup"]
---
# Sub Duplicate Finder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sub_dup_finder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Identifie et nettoie les fichiers .sub en double sur le stockage.

![Capture d'écran de Sub Duplicate Finder sur Flipper Zero](/pack/screens/sub_dup_finder.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Sous-dossier** | `Files` |
| **Chemin SD** | `/ext/apps/Sub-GHz/Files/sub_dup_finder.fap` |
| **Auteur** | Endika |
| **Version** | `1.3.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/sub_dup_finder) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Endika/flipper-sub-dup" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Files → Sub Duplicate Finder`, choisissez `Folder:` (`..` remonte d'un niveau) et sélectionnez `[Use this folder]` (mémorisé entre lancements, `/ext/subghz` par défaut).
- Lancez `Find Duplicates` pour scanner les fichiers `*.sub` à un niveau de profondeur dans le dossier choisi (sous-dossiers exclus ; 128 fichiers max par scan).
- Les candidats sont comparés par CRC32 et taille puis vérifiés octet par octet avant que `Delete` ne supprime le fichier `.sub` sélectionné de la carte SD.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Endika/flipper-sub-dup)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/sub_dup_finder)
- [← Toutes les applications des packs](/fr/apps/pack/)
