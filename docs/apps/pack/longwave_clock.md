---
title: "Longwave Clock"
description: "Decode or demonstrate long wave time signals."
pack: extra
category: "GPIO"
appid: "longwave_clock"
lastUpdated: false
original: ["https://github.com/flipper_longwave_clock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_longwave_clock"]
---
# Longwave Clock

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/longwave_clock.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Decode or demonstrate long wave time signals.

![Longwave Clock screenshot on Flipper Zero](/pack/screens/longwave_clock.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/longwave_clock.fap` |
| **Author** | @m7i-org |
| **Version** | `0.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/longwave_clock) |

## How to use

- Connect a longwave time-signal receiver output to a configurable GPIO data pin (`A4`, `A7`, `B2`, `C0`, or `C1`).
- Open `Apps → GPIO → Longwave Clock` and configure `Data pin`, `GPIO data`, and `Run mode` to decode or demonstrate signals.
- DCF77 and MSF configs are stored in `/ext/apps_data/longwave_clock/`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/flipper_longwave_clock)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_longwave_clock)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/longwave_clock)
- [← All Pack Apps](/apps/pack/)
