---
title: "Vexed"
description: "Vexed - classic Palm.OS puzzle game."
pack: extra
category: "Games"
appid: "game_vexed"
lastUpdated: false
original: ["https://github.com/dlvoy/flipper-zero-vexed", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vexed"]
---
# Vexed

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/game_vexed.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Games / Puzzle</span>
</div>

Vexed - classic Palm.OS puzzle game.

![Vexed screenshot on Flipper Zero](/pack/screens/game_vexed.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Games |
| **Subfolder** | `Puzzle` |
| **SD path** | `/ext/apps/Games/Puzzle/game_vexed.fap` |
| **Author** | Dominik Dzienia |
| **Version** | `1.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/game_vexed) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/dlvoy/flipper-zero-vexed" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Games → Puzzle → Vexed` to clear all bricks in the fewest moves (add custom levels in `/ext/apps_data/game_vexed/extra_levels`; scores save in `/ext/apps_data/game_vexed/scores`).
- Select bricks with `Left`/`Right` (cycle sideways) and `Up`/`Down` (nearest brick above/below).
- If a brick can move only one way (pulsating frame + arrow), press `OK` to slide it immediately; if it can move both ways, press `OK` first, then `Left`/`Right`.
- Unsupported bricks fall with gravity and touching matching bricks explode; leaving any lone or blocked brick loses the level.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/dlvoy/flipper-zero-vexed)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vexed)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/game_vexed)
- [← All Pack Apps](/apps/pack/)
