---
title: "VK Thermo"
description: "Read temperature from your VivoKey Thermo or Temptress via NFC. Supports TMP112/117/119 sensors. Multi-device tracking, history, and graph views."
pack: extra
category: "NFC"
appid: "vk_thermo"
lastUpdated: false
original: ["https://github.com/VivoKey/vkthermo-flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo"]
---
# VK Thermo

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vk_thermo.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Read temperature from your VivoKey Thermo or Temptress via NFC. Supports TMP112/117/119 sensors. Multi-device tracking, history, and graph views.

![VK Thermo screenshot on Flipper Zero](/pack/screens/vk_thermo.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/vk_thermo.fap` |
| **Author** | VivoKey Technologies |
| **Version** | `1.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/VivoKey/vkthermo-flipper" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → VK Thermo` (continuous scanning starts automatically) and hold the NFC antenna over a VivoKey Thermo or Temptress ISO15693 implant.
- On Scan: `Left` opens Graph, `OK` opens Log, `Right` opens Settings (`Temp Unit:`, `EH Timeout:`, `Vibro/Haptic:`, `Sound:`, `LED FX:`), `Back` exits.
- In Log/Graph: `Left`/`Right` cycle tracked UIDs; hold `OK` in Log to clear history, or press `OK` in Graph to toggle comparison mode.
- Readings auto-export per UID to `/ext/apps_data/vk_thermo/<UID>.csv` (`timestamp,device_type,celsius,fahrenheit,celsius2,fahrenheit2`).

## Pack notes

Read temperature from VivoKey Thermo implants via ISO15693 NFC.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/VivoKey/vkthermo-flipper)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo)
- [← All Pack Apps](/apps/pack/)
