---
title: "Tesla Mod"
description: "Tesla CAN bus toolkit — FSD region-gate bypass, nag killer, BMS dashboard, and more. Requires CAN Add-On."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Tesla CAN bus toolkit — FSD region-gate bypass, nag killer, BMS dashboard, and more. Requires CAN Add-On.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Author** | hypery11 |
| **Version** | `2.16.1` |
| **Official Catalog** | Not in official catalog |

## How to use

- Attach a CAN Add-On board to Flipper GPIO (`A4`, `A6`, `A7`, `B3`) and connect to the vehicle CAN bus.
- Open `Apps → GPIO → Tesla Mod`, choose `HW3` or `HW4 (FSD V14)`, and use the BMS dashboard or vehicle toggles (`Hazard Lights`, `Auto Wipers Off`, etc.).
- Captures (`.bin`, `.json`) are stored in `/ext/apps_data/tesla_mod/captures`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/hypery11/flipper-tesla-fsd)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← All Pack Apps](/apps/pack/)
