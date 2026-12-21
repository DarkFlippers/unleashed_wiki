---
title: "AC Detector"
description: "Identify the IR protocol an air conditioner remote speaks."
pack: extra
category: "Infrared"
appid: "ac_detector"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_ac", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector"]
---
# AC Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ac_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared / ACs</span>
</div>

Identify the IR protocol an air conditioner remote speaks.

![AC Detector screenshot on Flipper Zero](/pack/screens/ac_detector.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **Subfolder** | `ACs` |
| **SD path** | `/ext/apps/Infrared/ACs/ac_detector.fap` |
| **Author** | xMasterX |
| **Version** | `1.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/xMasterX/flipper_ac" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Infrared → ACs → AC Detector` to identify which AC remote app matches your air conditioner.
- Point your original AC remote at the Flipper IR window and press `Power` to capture and decode its frame.
- The detector reports the actual IR protocol, common brands using it, and the matching remote to open under `Apps → Infrared → ACs`.
- Always detect rather than guessing by badge—OEM units often share protocols across brands (e.g., Mitsubishi Electric vs Heavy Industries, or Sharp/Gree remotes using Kelvinator).

## Pack notes

Identifies which AC protocol a remote speaks.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/xMasterX/flipper_ac)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector)
- [← All Pack Apps](/apps/pack/)
