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

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/pokemon.fap` |
| **Auteur** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Version** | `[2, 3]` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/pokemon) |

## Utilisation

- Reliez un câble link Game Boy aux broches GPIO configurables du Flipper et assignez `SI`/`SO` dans `Select EXT Pinout`.
- Ouvrez `Apps → GPIO → Pokemon Trade Tool`, choisissez `Gen I (R/B/Y non-JPN)` ou `Gen II (G/S/C non-JPN)`, puis définissez `Select Types`, `Select Moves` et le genre.
- Choisissez `Trade PKMN` pour lancer l'échange avec la Game Boy, ou `Reset Connection` si la liaison doit être réinitialisée.

## Notes du pack

Mises à jour par R4g3D.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/pokemon)
- [← Toutes les applications des packs](/fr/apps/pack/)
