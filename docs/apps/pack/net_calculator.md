---
title: "Net Calculator"
description: "Offline IPv4 VLSM subnet calculator."
pack: extra
category: "Tools"
appid: "net_calculator"
lastUpdated: false
original: ["https://www.wolfror.com/products/netcalculator-for-flipper-zero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator"]
---
# Net Calculator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/net_calculator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools</span>
</div>

Offline IPv4 VLSM subnet calculator.

![Net Calculator screenshot on Flipper Zero](/pack/screens/net_calculator.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **SD path** | `/ext/apps/Tools/net_calculator.fap` |
| **Author** | WolfRor |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/net_calculator) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/WolfRorDev/Net-Calculator-for-Flipper-Zero" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Net Calculator`, set the parent network `IP` (4 decimal octets, auto-normalized to network address) and `Prefix` (`/8` to `/30`).
- Select `Add host request` to add up to 16 subnet host counts (auto-sorted largest to smallest with overflow detection).
- Open `Requests` (`Up`/`Down` to select, `OK` to remove) to edit the list, or choose `Reset` to clear all entries.
- Select `Calculate` to compute offline IPv4 VLSM network, first/last usable host, and broadcast addresses.

## Pack notes

IP subnet / network calculator.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://www.wolfror.com/products/netcalculator-for-flipper-zero)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/net_calculator)
- [← All Pack Apps](/apps/pack/)
