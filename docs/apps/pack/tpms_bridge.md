---
title: "TPMS Bridge"
description: "Reads car tyre pressure sensors: 39 protocols, pressure, temperature, signal."
pack: extra
category: "Sub-GHz"
appid: "tpms_bridge"
lastUpdated: false
original: ["https://github.com/VishovVladimir/flipper-zero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge"]
---
# TPMS Bridge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms_bridge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Reads car tyre pressure sensors: 39 protocols, pressure, temperature, signal.

![TPMS Bridge screenshot on Flipper Zero](/pack/screens/tpms_bridge.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/Sub-GHz/Sensors/tpms_bridge.fap` |
| **Author** | Vishov Vladimir |
| **Version** | `1.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/tpms_bridge) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/VishovVladimir/flipper-zero-tpms" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Sensors → TPMS Bridge` to scan 39 automotive TPMS protocols simultaneously via the CC1101.
- View detected sensors with signal levels on-screen and open any entry for pressure, temperature, and detail readouts.
- Decoded frames also stream as line-delimited JSON over the USB CLI for optional desktop charting and CSV export.
- Note: Jeep/Citroen and Schrader 3039/Subaru SMD3MA4 share overlapping frame formats that can scale reported pressure.

## Pack notes

Reads TPMS tyre-pressure sensors.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/VishovVladimir/flipper-zero-tpms)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/tpms_bridge)
- [← All Pack Apps](/apps/pack/)
