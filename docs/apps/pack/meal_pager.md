---
title: "Restaurant Pager Trigger"
description: "This app triggers restaurant pagers in a brute force manner, useful to test if devices are still functional."
pack: extra
category: "Sub-GHz"
appid: "meal_pager"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-meal-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager"]
---
# Restaurant Pager Trigger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/meal_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

This app triggers restaurant pagers in a brute force manner, useful to test if devices are still functional.

![Restaurant Pager Trigger screenshot on Flipper Zero](/pack/screens/meal_pager.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Author** | leedave |
| **Version** | `1.3` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/leedave/flipper-zero-meal-pager" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Restaurant Pager Trigger`; in `Settings`, pick one `Pager Type:`, `Signal Repeat` (`1`–`10`; `0` sends none), `First/Last Station` (≤10 rec.), and `First/Last Pager` (`0`–`31` typical).
- Choose `Send Data` to transmit triggers across the range (`5V` GPIO pin 1 supported for external RF boards); blinking yellow LED = generating codes, blinking purple LED = transmitting.
- Keep station/pager ranges small so generated signals do not exhaust RAM; app data and `.sub` files store under `/ext/apps_data/meal_pager` and `/ext/subghz`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/leedave/flipper-zero-meal-pager)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← All Pack Apps](/apps/pack/)
