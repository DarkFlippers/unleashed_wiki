---
title: "Quac!"
description: "Télécommande universelle à action rapide : organisez et lancez des actions Sub-GHz, Infrarouge, NFC, RFID et playlists depuis un seul menu."
pack: base
category: "Tools"
appid: "quac"
lastUpdated: false
original: ["https://github.com/rdefeo/quac", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac"]
---
# Quac!

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/quac.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Outils</span>
</div>

Télécommande universelle à action rapide : organisez et lancez des actions Sub-GHz, Infrarouge, NFC, RFID et playlists depuis un seul menu.

![Capture d'écran de Quac! sur Flipper Zero](/pack/screens/quac.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Outils |
| **Chemin SD** | `/ext/apps/Tools/quac.fap` |
| **Auteur** | Roberto De Feo |
| **Version** | `0.10.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/quac) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/rdefeo/quac" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Enregistrez d'abord vos signaux dans les applications natives du Flipper, puis ouvrez `Apps → Tools → Quac!` pour lancer des fichiers `.sub`, `.ir`, `.nfc`, `.rfid`, `.ibtn`, `.picopass` et playlists depuis un seul menu.
- Appuyez sur `OK` pour ouvrir un dossier ou jouer un signal (la LED bleue clignote pendant l'émission), `Up`/`Down` pour naviguer et `Back` pour remonter d'un dossier.
- Maintenez `Right` sur un élément pour `* IMPORT ALL *`, `Import Here`, `Import Link Here`, `Create Group`, `Rename` ou `Delete`.
- Les durées d'émulation par défaut (`RFID` 2,5 s ; `NFC`/`iButton`/`Picopass` 1 s) et l'affichage se règlent dans `Settings` ; les fichiers `.sub` à code tournant réenregistrent automatiquement leur compteur après lecture.

## Notes du pack

Divers correctifs par @WillyJL, correctifs Sub-GHz récents et fichiers Link par @xMasterX, et premiers correctifs Sub-GHz par Dmitry.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/rdefeo/quac)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/quac)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/quac)
- [← Toutes les applications des packs](/fr/apps/pack/)
