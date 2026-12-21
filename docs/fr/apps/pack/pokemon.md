---
title: "Pokemon Trade Tool"
description: "Échange de Pokémon entre le Flipper Zero et la Game Boy, compatible avec les jeux non japonais de 1re et 2e génération."
pack: extra
category: "GPIO"
appid: "pokemon"
lastUpdated: false
original: ["https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading"]
---
# Pokemon Trade Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pokemon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Échange de Pokémon entre le Flipper Zero et la Game Boy, compatible avec les jeux non japonais de 1re et 2e génération.

![Capture d'écran de Pokemon Trade Tool sur Flipper Zero](/pack/screens/pokemon.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/pokemon.fap` |
| **Auteur** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Version** | `[2, 3]` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/pokemon) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un câble link Game Boy Color (ou un module GB Link) au GPIO du Flipper et assignez `SI`/`SO` dans `Select EXT Pinout`.
- Ouvrez `Apps → GPIO → Pokemon Trade Tool` et sélectionnez `Gen I (R/B/Y non-JPN)` ou `Gen II (G/S/C non-JPN)` — n'échangez PAS avec des cartouches japonaises, au risque de corrompre ou d'effacer les sauvegardes.
- Personnalisez Pokémon, surnom, niveau, attaques, EV/IV, nom/ID du dresseur, types Gen I ou objet tenu, chromatique, genre, Pokérus et forme de Zarbi en Gen II.
- Lancez `Trade PKMN` (les Pokémon échangés restent en mémoire sur le Flipper pour sortir, les modifier et les renvoyer) ou utilisez `Reset Connection` pour réinitialiser la liaison.

## Notes du pack

Mises à jour par R4g3D.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/pokemon)
- [← Toutes les applications des packs](/fr/apps/pack/)
