---
title: "Pokemon Trade Tool"
description: "Pokemon exchange from Flipper Zero to Game Boy, supports Generation I & II non-Japanese games."
pack: extra
category: "GPIO"
appid: "pokemon"
lastUpdated: false
original: ["https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading"]
---
# Pokemon Trade Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pokemon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Pokemon exchange from Flipper Zero to Game Boy, supports Generation I & II non-Japanese games.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/pokemon.fap` |
| **Author** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Version** | `[2, 3]` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/pokemon) |

## How to use

- Wire a Game Boy link cable to configurable Flipper GPIO pins and assign `SI`/`SO` under `Select EXT Pinout`.
- Open `Apps → GPIO → Pokemon Trade Tool`, choose `Gen I (R/B/Y non-JPN)` or `Gen II (G/S/C non-JPN)`, and set `Select Types`, `Select Moves`, and gender.
- Choose `Trade PKMN` to exchange with the Game Boy, or `Reset Connection` if the link needs a restart.

## Pack notes

Updates by R4g3D.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/pokemon)
- [← All Pack Apps](/apps/pack/)
