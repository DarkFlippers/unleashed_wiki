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

![Telink SWS screenshot on Flipper Zero](/pack/screens/telink_sws.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/ngxson/flipper-telink" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire target `SWS` to Flipper `C0` (`pin 16`), `C1` (`pin 15`), or `C3` (`pin 7`), target `VCC` to `3V3` (`pin 9`), and `GND` to `GND`.
- Open `Apps → GPIO → Programmers → Telink SWS` and run `sws help` over the Flipper CLI to view commands and pin/timing state.
- Initialize a TLSR chip with `sws power on`, `sws pin c0`, and `sws act`, then identify it via `sws id` and `sws jedec`.
- Dump verified SPI flash to the SD card with commands like `sws dump 0 0x80000 /ext/fw.bin`.

## Pack notes

SWire (SWS) master for Telink TLSR chips - probe, read RAM/registers and dump SPI flash over bitbang, driven from the `sws` CLI command.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/ngxson/flipper-telink)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/telink_sws)
- [← All Pack Apps](/apps/pack/)
