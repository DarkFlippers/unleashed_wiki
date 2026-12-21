---
title: "T5577 Raw Writer"
description: "Écrit directement des blocs de configuration et de données bruts sur des tags RFID 125 kHz T5577."
pack: extra
category: "RFID"
appid: "t5577_writer"
lastUpdated: false
original: ["https://github.com/zinongli/T5577_Raw_Writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer"]
---
# T5577 Raw Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Écrit directement des blocs de configuration et de données bruts sur des tags RFID 125 kHz T5577.

![Capture d'écran de T5577 Raw Writer sur Flipper Zero](/pack/screens/t5577_writer.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | RFID |
| **Chemin SD** | `/ext/apps/RFID/t5577_writer.fap` |
| **Auteur** | Torron |
| **Version** | `1.2` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/t5577_writer) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/zinongli/T5577_Raw_Writer" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → RFID → T5577 Raw Writer` et choisissez `Config` pour régler la modulation, l'horloge RF, le nombre de blocs et les données de blocs, ou `Load` pour charger un fichier `.t5577`.
- Maintenez un tag T5577 125 kHz contre le dos du Flipper et sélectionnez `Write`, ou choisissez `Save` pour enregistrer la configuration.
- Note : la configuration `.t5577` est lue uniquement depuis les données du Bloc 0 — modifier les libellés texte (`Modulation`, `RF Clock`, `Number of User Blocks`) dans le fichier n'a aucun effet.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/zinongli/T5577_Raw_Writer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/t5577_writer)
- [← Toutes les applications des packs](/fr/apps/pack/)
