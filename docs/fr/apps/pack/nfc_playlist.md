---
title: "NFC Playlist"
description: "Outil pour enchaîner l'émulation d'une liste de cartes NFC."
pack: extra
category: "NFC"
appid: "nfc_playlist"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist"]
---
# NFC Playlist

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_playlist.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Outil pour enchaîner l'émulation d'une liste de cartes NFC.

![Capture d'écran de NFC Playlist sur Flipper Zero](/pack/screens/nfc_playlist.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/nfc_playlist.fap` |
| **Auteur** | @acegoal07 |
| **Version** | `3.4` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → NFC Playlist` et utilisez `Create Playlist`, `Edit playlist`, `Rename` ou `Delete` (`Add`/`Remove`/`Move` éléments) pour gérer vos listes.
- Les playlists `.txt` listent un chemin `.nfc` par ligne (ex. `/ext/nfc/link.nfc`) dans `/ext/apps_data/nfc_playlist/playlists` (ou un autre dossier SD).
- Choisissez `Select playlist` pour parcourir et émuler automatiquement chaque carte `.nfc` à la suite.
- Configurez `Emulate time`, `Delay time`, `LED indicator`, `Skip errors`, `Loop`, `Time controls` et `User controls` (avance/retour manuel) dans `Settings`, puis lancez `Save settings`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist)
- [← Toutes les applications des packs](/fr/apps/pack/)
