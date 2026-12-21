---
title: "Laser Tag"
description: "Laser Tag game for Flipper Zero."
pack: extra
category: "Games"
appid: "laser_tag"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game"]
---
# Laser Tag

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/laser_tag.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Games / Arcade</span>
</div>

Laser Tag game for Flipper Zero.

![Laser Tag screenshot on Flipper Zero](/pack/screens/laser_tag.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Games |
| **Subfolder** | `Arcade` |
| **SD path** | `/ext/apps/Games/Arcade/laser_tag.fap` |
| **Author** | @RocketGod-git & @jamisonderek |
| **Version** | `2.3` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/laser_tag) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Games → Arcade → Laser Tag` on participating Flippers and press `Left`/`Right` to pick Red or Blue team.
- Aim the IR transceiver at opponents and press `OK` to fire, press `Down` to reload when out of ammo, and press `Back` to exit.
- Hot-swap an external GPIO IR blaster (e.g., Rabbit Labs Masta-Blasta on `5V` pin 1 / `A7` pin 2) anytime mid-game to switch weapons.
- Scan `T5577`/`EM4100` RFID ammo power-ups: `13 37 00 FD 0A` (universal), `13 37 A1 FD 0A` (Red), or `13 37 B2 FD 0A` (Blue) — change the last byte to adjust refill amount.

## Pack notes

Works via IR.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/laser_tag)
- [← All Pack Apps](/apps/pack/)
