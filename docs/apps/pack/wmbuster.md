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

- Open `Apps → Sub-GHz → Sensors → wM-Buster`, configure `Mode` (T1/C1/T+C/S1), `Filter`, `Sort by`, and `Module` in `Settings`, then run `Scan` (RX-only).
- Add AES-128 mode 5 keys in `Keys` and enable `Log to SD` to save captures under `/ext/apps_data/wmbuster`.
- Optionally connect an external radio over `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` with `5V GPIO (pin 1)`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/i12bp8/wmbuster)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← All Pack Apps](/apps/pack/)
