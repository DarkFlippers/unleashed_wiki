---
title: "Sub-GHz Scheduler"
description: "Send a single or repeated Sub-GHz signal at a given interval."
pack: base
category: "Sub-GHz"
appid: "subghz_scheduler"
lastUpdated: false
original: ["https://github.com/shalebridge/flipper-subghz-scheduler", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler"]
---
# Sub-GHz Scheduler

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_scheduler.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Send a single or repeated Sub-GHz signal at a given interval.

![Sub-GHz Scheduler screenshot on Flipper Zero](/pack/screens/subghz_scheduler.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/subghz_scheduler.fap` |
| **Author** | Patrick Edwards |
| **Version** | `3.5` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/subghz_scheduler) |

## How to use

- Open `Apps → Sub-GHz → Sub-GHz Scheduler` and pick `New Schedule` (or `Load Schedule` for `.sch` files in `/ext/subghz_scheduler`).
- Select a `.sub` file or `.txt` playlist and set the `H:M:S` interval (`Left`/`Right` field, `Up`/`Down` value, `OK` save).
- Configure timing (`Relative`/`Precise`), mode (`Normal`/`Immediate`/`One-Shot`), TX count (`x1`–`x6`), and delay before starting.

## Pack notes

Remake to work with all types of keys by @xMasterX.

## How to get it

Preinstalled in the default Unleashed build and the e build. To install separately, download the Base pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/subghz_scheduler)
- [← All Pack Apps](/apps/pack/)
