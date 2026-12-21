---
title: "Chief Cooker"
description: "Sub-GHz utility for interacting with compatible wireless sous-vide / kitchen RF remote devices."
pack: extra
category: "Sub-GHz"
appid: "chief_cooker"
lastUpdated: false
original: ["https://github.com/denr01/FZ-ChiefCooker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/chief_cooker"]
---
# Chief Cooker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/chief_cooker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sub-GHz utility for interacting with compatible wireless sous-vide / kitchen RF remote devices.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/chief_cooker.fap` |
| **Author** | Denr01 |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/denr01/FZ-ChiefCooker" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Chief Cooker` to receive, decode, edit, and transmit restaurant pager signals (e.g., Retekess T111, iBells ZJ-68).
- Captured signals decode station number, pager number, and action (`Ring`/`Mute`/etc.); switch encodings in real time if auto-detection misses.
- Edit the pager number or action to resend to a single pager or ring all pagers at once, and save named stations into food-court categories.
- Stations and settings live in `/ext/apps_data/chief_cooker/stations` and `config.fff`; supports an external `CC1101` module (`5V GPIO` pin 1) for extended range.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/denr01/FZ-ChiefCooker)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/chief_cooker)
- [← All Pack Apps](/apps/pack/)
