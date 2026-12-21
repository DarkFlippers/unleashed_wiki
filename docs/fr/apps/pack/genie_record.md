---
title: "Genie Door Recorder"
description: "Extrait les codes d'une télécommande de porte de garage Genie dans un fichier .GNE et permet de rejouer ce fichier vers un ouvre-porte Genie."
pack: extra
category: "Sub-GHz"
appid: "genie_record"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder"]
---
# Genie Door Recorder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/genie_record.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Extrait les codes d'une télécommande de porte de garage Genie dans un fichier .GNE et permet de rejouer ce fichier vers un ouvre-porte Genie.

![Capture d'écran de Genie Door Recorder sur Flipper Zero](/pack/screens/genie_record.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/genie_record.fap` |
| **Auteur** | jamisonderek |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/genie_record) |

## Utilisation

- Ouvrez `Apps → Sub-GHz → Genie Door Recorder` et configurez `Frequency` et `Genie File` dans `Config`.
- Sélectionnez `Learn` pour extraire les codes de télécommande de garage Genie dans un fichier `.GNE`, puis choisissez `Send` pour les rejouer vers l'ouvre-porte.
- Les fichiers sont enregistrés dans `/ext/apps_data` (`.txt` / `.GNE`), avec prise en charge de GPIO `A7 (pin 2)` pour les entrées/sorties de signal.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/jamisonderek/flipper-zero-tutorials)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/genie_record)
- [← Toutes les applications des packs](/fr/apps/pack/)
