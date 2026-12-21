---
title: "T5577 Raw Writer"
description: "Write raw configuration and data blocks directly to T5577 125 kHz RFID tags."
pack: extra
category: "RFID"
appid: "t5577_writer"
lastUpdated: false
original: ["https://github.com/zinongli/T5577_Raw_Writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer"]
---
# T5577 Raw Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Write raw configuration and data blocks directly to T5577 125 kHz RFID tags.

![T5577 Raw Writer screenshot on Flipper Zero](/pack/screens/t5577_writer.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | RFID |
| **SD path** | `/ext/apps/RFID/t5577_writer.fap` |
| **Author** | Torron |
| **Version** | `1.2` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/t5577_writer) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/zinongli/T5577_Raw_Writer" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → RFID → T5577 Raw Writer` and pick `Config` to set modulation, RF clock, block count, and block data, or `Load` a `.t5577` file.
- Hold a T5577 125 kHz tag against the back of the Flipper and select `Write`, or choose `Save` to store the layout.
- Note: `.t5577` config is read solely from Block 0 data—editing text labels (`Modulation`, `RF Clock`, `Number of User Blocks`) in the file has no effect.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/zinongli/T5577_Raw_Writer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/t5577_writer)
- [← All Pack Apps](/apps/pack/)
