---
title: "FZReader"
description: "Liseuse de livres électroniques au format EPUB."
pack: extra
category: "Tools"
appid: "fzreader"
lastUpdated: false
original: ["https://github.com/Leptopt1los/fzreader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader"]
---
# FZReader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fzreader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Outils</span>
</div>

Liseuse de livres électroniques au format EPUB.

![Capture d'écran de FZReader sur Flipper Zero](/pack/screens/fzreader.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Outils |
| **Chemin SD** | `/ext/apps/Tools/fzreader.fap` |
| **Auteur** | @leptopt1los |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/fzreader) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Leptopt1los/fzreader" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Placez des livres `.epub` non chiffrés sur votre carte SD, puis ouvrez `Apps → Tools → FZReader` et sélectionnez un livre (prend en charge les alphabets latin et cyrillique ; sans ZIP64, images ni mise en page de tableaux).
- Commandes de lecture : `Left`/`Right` tournent les pages, maintenir `Up`/`Down` change la taille de police, `OK` ouvre les infos et le saut de page, `Back` choisit un autre livre et maintenir `Back` enregistre la position et quitte.
- Sur l'écran info/saut, appuyez sur `Left`/`Right` pour avancer de 1 page ou maintenez pour accélérer (`1`→`2`→`4`→...→`64` pages), appuyez sur `OK` pour sauter, `Back` pour annuler ou maintenez `Back` pour enregistrer et quitter.
- La position de lecture et la taille de police sont enregistrées dans `/ext/apps_data/fzreader/state.txt` et rouvrent automatiquement le dernier livre si son chemin et sa taille correspondent toujours.

## Notes du pack

Liseuse EPUB : cyrillique et latin, taille de police réglable, saut de chapitre/page, sauvegarde et restauration de la position de lecture.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Leptopt1los/fzreader)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fzreader)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/fzreader)
- [← Toutes les applications des packs](/fr/apps/pack/)
