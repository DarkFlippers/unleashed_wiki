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

![Pokemon Trade Tool screenshot on Flipper Zero](/pack/screens/pokemon.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/pokemon.fap` |
| **Author** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Version** | `[2, 3]` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/pokemon) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a Game Boy Color link cable (or GB Link module) to Flipper GPIO and assign `SI`/`SO` under `Select EXT Pinout`.
- Open `Apps → GPIO → Pokemon Trade Tool` and select `Gen I (R/B/Y non-JPN)` or `Gen II (G/S/C non-JPN)`—do NOT trade with Japanese cartridges, which risks corrupting or erasing saves.
- Customize Pokemon, Nickname, Level, Moves, EV/IV, OT Name/ID, Gen I Types, or Gen II Held Item, Shininess, Gender, Pokerus, and Unown form.
- Run `Trade PKMN` (traded Pokemon stay in Flipper memory so you can back out, edit them, and trade back) or use `Reset Connection` to restart the link.

## Pack notes

Updates by R4g3D.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/pokemon)
- [← All Pack Apps](/apps/pack/)
