---
title: "Telink SWS"
description: "Telink SWire (SWS) master: probe, read RAM/regs, dump SPI flash."
pack: extra
category: "GPIO"
appid: "telink_sws"
lastUpdated: false
original: ["https://github.com/ngxson/flipper-telink", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws"]
---
# Telink SWS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/telink_sws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Telink SWire (SWS) master: probe, read RAM/regs, dump SPI flash.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Programmers` |
| **SD path** | `/ext/apps/GPIO/Programmers/telink_sws.fap` |
| **Author** | ngxson |
| **Version** | `0.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/telink_sws) |

## How to use

- Wire the Telink TLSR SWS lines to Flipper GPIO `C0` (pin 16), `C1` (pin 15), and `C3` (pin 7) plus GND.
- Open `Apps → GPIO → Programmers → Telink SWS` and use the `sws` CLI command to probe chips, read RAM/registers, and dump SPI flash.

## Pack notes

SWire (SWS) master for Telink TLSR chips - probe, read RAM/registers and dump SPI flash over bitbang, driven from the `sws` CLI command.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/ngxson/flipper-telink)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/telink_sws)
- [← All Pack Apps](/apps/pack/)
