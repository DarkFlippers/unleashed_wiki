---
title: "Sub-GHz Playlist"
description: "Exécute une liste de fichiers Sub-GHz depuis un fichier .txt contenant les chemins des fichiers cibles."
pack: base
category: "Sub-GHz"
appid: "subghz_playlist"
lastUpdated: false
original: ["https://github.com/DarkFlippers/unleashed-firmware/pull/62", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/playlist"]
---
# Sub-GHz Playlist

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_playlist.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Exécute une liste de fichiers Sub-GHz depuis un fichier .txt contenant les chemins des fichiers cibles.

![Capture d'écran de Sub-GHz Playlist sur Flipper Zero](/pack/screens/subghz_playlist.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/subghz_playlist.fap` |
| **Auteur** | @darmiel |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Créez une liste de lecture `.txt` dans `/ext/subplaylist` contenant un chemin de fichier `.sub` cible par ligne.
- Ouvrez `Apps → Sub-GHz → Sub-GHz Playlist`, choisissez votre liste `.txt` et émettez les signaux listés à la suite.

## Notes du pack

Refonte par @xMasterX pour fonctionner avec tous les types de clés.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/unleashed-firmware/pull/62)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/playlist)
- [← Toutes les applications des packs](/fr/apps/pack/)
