---
title: "TPMS Reader"
description: "Use SubGHz and RFID to read or activate TPMS sensors."
pack: extra
category: "Sub-GHz"
appid: "tpms"
lastUpdated: false
original: ["https://github.com/wosk/flipperzero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver"]
---
# TPMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Use SubGHz and RFID to read or activate TPMS sensors.

![TPMS Reader screenshot on Flipper Zero](/pack/screens/tpms.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **Subfolder** | `Sensors` |
| **SD path** | `/ext/apps/Sub-GHz/Sensors/tpms.fap` |
| **Author** | @wosk |
| **Version** | `2.0` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/tpms) |

## How to use

- Open `Apps → Sub-GHz → Sensors → TPMS Reader`, choose `Read TPMS`, and set `Frequency:`, `Hopping:`, or `Modulation:` (FSK/OOK) to receive sensor packets.
- For stationary sensors, pick `Relearn` (or `Relearn 125kHz`), hold the back of the Flipper Zero next to the valve, and press `Right` for a 1-second 125 kHz wake pulse.
- Use `Lock Keyboard` during monitoring (`5V GPIO (pin 1)` is supported for external Sub-GHz modules).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/wosk/flipperzero-tpms)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/tpms)
- [← All Pack Apps](/apps/pack/)
