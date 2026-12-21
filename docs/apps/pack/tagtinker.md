---
title: "TagTinker"
description: "Educational ESL study tool for owned hardware."
pack: extra
category: "Infrared"
appid: "tagtinker"
lastUpdated: false
original: ["https://github.com/i12bp8/TagTinker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker"]
---
# TagTinker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tagtinker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

Educational ESL study tool for owned hardware.

![TagTinker screenshot on Flipper Zero](/pack/screens/tagtinker.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/tagtinker.fap` |
| **Author** | i12bp8 |
| **Version** | `2.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/i12bp8/TagTinker" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Infrared → TagTinker` to send IR commands (`Change Page`, `Diagnostic Page`) or dithered `.bmp` images (via the web image preparer) to owned IR ESLs.
- Set `Page`, `Duration`/`Forever`, and `Repeats`, then choose `>> Transmit <<`; configure `Width`, `Height`, and `Color` (`>> Save <<`, stored in `/ext/apps_data/tagtinker`).
- Only infrared ESLs matching digits 13–16 of the 17-character barcode work (2.4 GHz RF tags like VUSION/Hanshow are unsupported; `+ Scan NFC` cannot detect IR vs RF).
- Warning: many IR ESLs store firmware and address in volatile RAM—removing or draining the battery can permanently wipe the tag.
- Optionally connect a UART companion on `TX` (`pin 13`) / `RX` (`pin 14`).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/i12bp8/TagTinker)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker)
- [← All Pack Apps](/apps/pack/)
