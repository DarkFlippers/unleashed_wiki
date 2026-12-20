---
title: "CAN Commander"
description: "CAN bus diagnostic and analysis toolkit for external MCP2515/CAN modules: sniff frames, send messages, and inspect bus traffic."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

CAN bus diagnostic and analysis toolkit for external MCP2515/CAN modules: sniff frames, send messages, and inspect bus traffic.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/can_commander.fap` |
| **Author** | MatthewKuKanich |
| **Version** | `2.3` |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect an external MCP2515/CAN module to Flipper UART (`TX` 13 / `RX` 14) and 5V (pin 1) as required.
- Open `Apps → GPIO → CAN Commander` to configure `CAN0`/`CAN1` settings and filters, monitor traffic, or inject custom bytes.
- Manage `.cfg` profiles, DBC configs, and slot sets under `/ext/apps_data/can_commander/`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/MatthewKuKanich/CAN_Commander)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← All Pack Apps](/apps/pack/)
