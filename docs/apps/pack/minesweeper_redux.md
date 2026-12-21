---
title: "Mine Sweeper"
description: "Flipper Zero Minesweeper Implementation."
pack: base
category: "Games"
appid: "minesweeper_redux"
lastUpdated: false
original: ["https://github.com/squee72564/F0_Minesweeper_Fap", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper"]
---
# Mine Sweeper

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/minesweeper_redux.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Games / Puzzle</span>
</div>

Flipper Zero Minesweeper Implementation.

![Mine Sweeper screenshot on Flipper Zero](/pack/screens/minesweeper_redux.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Games |
| **Subfolder** | `Puzzle` |
| **SD path** | `/ext/apps/Games/Puzzle/minesweeper_redux.fap` |
| **Author** | Alexander Rodriguez |
| **Version** | `1.6` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/minesweeper) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/squee72564/F0_Minesweeper_Fap" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Games → Puzzle → Mine Sweeper` to play; corners are safe starts, and with `Ensure Solvable` enabled, `(0,0)` is guaranteed solvable without guessing.
- Use the D-pad (hold to keep moving) to navigate, press `OK` to reveal a tile, and hold `OK` on a cleared number with matching flags to clear surrounding tiles.
- Hold `Back` on an uncleared tile to toggle a flag, or hold `Back` on a cleared tile to jump toward nearby uncleared tiles.
- Press `Back` to open Settings and adjust `Difficulty`, `Board Width`, `Board Height`, `Ensure Solvable`, `Wrap`, `Feedback`, and `Right For Info`.

## Pack notes

Old version by @panki27 is published in official catalogue, will be replaced with redux version by @squee72564.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/squee72564/F0_Minesweeper_Fap)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/minesweeper)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/minesweeper)
- [← All Pack Apps](/apps/pack/)
