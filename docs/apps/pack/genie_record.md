---
title: "Genie Door Recorder"
description: "This application extracts the codes from a Genie garage door remote into a .GNE file. It also plays back a .GNE file to a Genie garage door opener."
pack: extra
category: "Sub-GHz"
appid: "genie_record"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder"]
---
# Genie Door Recorder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/genie_record.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

This application extracts the codes from a Genie garage door remote into a .GNE file. It also plays back a .GNE file to a Genie garage door opener.

![Genie Door Recorder screenshot on Flipper Zero](/pack/screens/genie_record.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/genie_record.fap` |
| **Author** | jamisonderek |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/genie_record) |

## How to use

- Open `Apps → Sub-GHz → Genie Door Recorder` and configure `Frequency` and `Genie File` under `Config`.
- Select `Learn` to extract Genie garage remote codes into a `.GNE` file, then choose `Send` to play it back to the opener.
- Files save under `/ext/apps_data` (`.txt` / `.GNE`), with GPIO `A7 (pin 2)` supported for signal I/O.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/jamisonderek/flipper-zero-tutorials)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/genie_record)
- [← All Pack Apps](/apps/pack/)
