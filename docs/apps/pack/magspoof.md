---
title: "MagSpoof"
description: "Enables wireless transmission of magstripe data."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Enables wireless transmission of magstripe data.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/magspoof.fap` |
| **Author** | Zachary Weiss |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/magspoof) |

## How to use

- Connect your MagSpoof transmit coil/driver (or reader) to configurable Flipper GPIO pins and 5V (pin 1) as needed.
- Place magstripe track files in `/ext/mag` or `/ext/magspoof`, then open `Apps → GPIO → MagSpoof`.
- Configure `Input pin`, `Output pin`, `TX via`, `Clock`, `Track`, `Reverse`, `Repeat`, and `Interpacket`, then choose `Emulate`.

## Pack notes

Read mode by hummusec - + GPIO & Power fixes.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/zacharyweiss/magspoof_flipper)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/magspoof)
- [← All Pack Apps](/apps/pack/)
