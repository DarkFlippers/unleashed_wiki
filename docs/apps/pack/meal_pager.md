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

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/meal_pager.fap` |
| **Author** | leedave |
| **Version** | `1.3` |
| **Official Catalog** | Not in official catalog |

## How to use

- Open `Apps → Sub-GHz → Restaurant Pager Trigger` and configure `Pager Type:`, `Signal Repeat`, `Set First/Last Station`, and `Set First/Last Pager` in `Settings`.
- Choose `Send Data` to transmit test triggers across the selected range (`5V GPIO (pin 1)` is supported for external RF boards).
- App data and `.sub` files are stored under `/ext/apps_data/meal_pager` and `/ext/subghz`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/leedave/flipper-zero-meal-pager)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/meal_pager)
- [← All Pack Apps](/apps/pack/)
