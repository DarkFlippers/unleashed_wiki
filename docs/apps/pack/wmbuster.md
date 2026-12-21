---
title: "wM-Buster"
description: "EU wM-Bus listener: T1/C1/T+C/S1, AES-128 mode 5, OMS DIF/VIF, manufacturer drivers. RX-only."
pack: extra
category: "Sub-GHz"
appid: "wmbuster"
lastUpdated: false
original: ["https://github.com/i12bp8/wmbuster", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster"]
---
# wM-Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wmbuster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

EU wM-Bus listener: T1/C1/T+C/S1, AES-128 mode 5, OMS DIF/VIF, manufacturer drivers. RX-only.

![wM-Buster screenshot on Flipper Zero](/pack/screens/wmbuster.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/Sub-GHz/Sensors/wmbuster.fap` |
| **Author** | wm-buster |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/i12bp8/wmbuster" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Sensors → wM-Buster` to passively listen for 868 MHz EU wireless M-Bus utility meters (strictly RX-only; use only on meters you own).
- Configure `Mode` (`T+C` default decodes both T1 and C1, or `T1`/`C1`/`S1`), `Filter`, `Sort by`, and `Module` in `Settings`, then run `Scan`.
- Select any meter in the RSSI/packet list to inspect parsed EN 13757-3 values, raw hex, and frame stats.
- Add AES-128 mode 5 keys in `Keys` (or drop `keys.csv` on SD) and enable `Log to SD` to save telegrams under `/ext/apps_data/wmbuster/` for `wmbusmeters`/`rtl_433`.
- Optional external CC1101 connects via `SPI` (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) and `5V` (`pin 1`).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/i12bp8/wmbuster)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← All Pack Apps](/apps/pack/)
