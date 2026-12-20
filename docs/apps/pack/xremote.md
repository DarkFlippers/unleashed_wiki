---
title: "Cross Remote"
description: "One-Click, sends multiple commands."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

One-Click, sends multiple commands.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/xremote.fap` |
| **Author** | Leedave |
| **Version** | `3.5` |
| **Official Catalog** | Not in official catalog |

## How to use

- Open `Apps → Infrared → Cross Remote` and select `New Command Chain` to build a multi-step macro.
- Add `Infrared` (`.ir` from `/ext/infrared`), `SubGhz` (`.sub`), and `Pause` steps, adjust `Set Timing`, and `Save`.
- Use `Run Saved Command` or `Edit / Delete Command` to replay or manage macros in `/ext/apps_data/xremote`.
- Supports 5V GPIO (`pin 1`) power when transmitting via external IR or Sub-GHz modules.

## Pack notes

One-click macro remote: sends multiple IR/Sub-GHz commands.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/leedave/flipper-zero-cross-remote)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← All Pack Apps](/apps/pack/)
