---
title: "Pinball0"
description: "Playable tabletop pinball game with flippers, bumpers, and high-score tracking."
pack: extra
category: "Games"
appid: "pinball0"
lastUpdated: false
original: ["https://github.com/rdefeo/pinball0", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0"]
---
# Pinball0

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pinball0.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Games / Arcade</span>
</div>

Playable tabletop pinball game with flippers, bumpers, and high-score tracking.

![Pinball0 screenshot on Flipper Zero](/pack/screens/pinball0.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Games |
| **Subfolder** | `Arcade` |
| **SD path** | `/ext/apps/Games/Arcade/pinball0.fap` |
| **Author** | Roberto De Feo |
| **Version** | `0.5.2` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/pinball0) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/rdefeo/pinball0" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Games → Arcade → Pinball0` and pick a table (default and custom JSON tables live in `/apps_assets/pinball0/tables`).
- Controls: `OK` launches the ball, `Left`/`Right` fire flippers, `Back` returns to menu or exits, and `Up` bumps the table (max 1/sec; a 3rd bump tilts and loses the ball when `tilt_detect` is enabled).
- Select `SETTINGS` (last entry in the table list) to toggle Sound, LED, Vibration, and Debug mode (`Up`/`Down` to navigate, `OK` to toggle; saved in `/data/.pinball0.conf`).
- The menu auto-exits after ~2 minutes of inactivity to save battery.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/rdefeo/pinball0)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/pinball0)
- [← All Pack Apps](/apps/pack/)
