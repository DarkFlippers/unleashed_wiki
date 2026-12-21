---
title: "Mine Sweeper"
description: "Implémentation du Démineur pour Flipper Zero."
pack: base
category: "Games"
appid: "minesweeper_redux"
lastUpdated: false
original: ["https://github.com/squee72564/F0_Minesweeper_Fap", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper"]
---
# Mine Sweeper

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/minesweeper_redux.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Jeux / Puzzle</span>
</div>

Implémentation du Démineur pour Flipper Zero.

![Capture d'écran de Mine Sweeper sur Flipper Zero](/pack/screens/minesweeper_redux.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Jeux |
| **Sous-dossier** | `Puzzle` |
| **Chemin SD** | `/ext/apps/Games/Puzzle/minesweeper_redux.fap` |
| **Auteur** | Alexander Rodriguez |
| **Version** | `1.6` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/minesweeper) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/squee72564/F0_Minesweeper_Fap" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Games → Puzzle → Mine Sweeper` pour jouer ; les coins sont des départs sûrs, et avec `Ensure Solvable` activé, `(0,0)` est garanti résoluble sans hasard.
- Utilisez le D-pad (maintenir pour continuer à avancer) pour vous déplacer, appuyez sur `OK` pour révéler une case et maintenez `OK` sur un chiffre entouré du bon nombre de drapeaux pour dégager les cases voisines.
- Maintenez `Back` sur une case cachée pour placer/retirer un drapeau, ou maintenez `Back` sur une case découverte pour sauter vers les cases cachées voisines.
- Appuyez sur `Back` pour ouvrir les réglages et ajuster `Difficulty`, `Board Width`, `Board Height`, `Ensure Solvable`, `Wrap`, `Feedback` et `Right For Info`.

## Notes du pack

L'ancienne version par @panki27 est publiée dans le catalogue officiel et sera remplacée par la version redux de @squee72564.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/squee72564/F0_Minesweeper_Fap)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/minesweeper)
- [← Toutes les applications des packs](/fr/apps/pack/)
