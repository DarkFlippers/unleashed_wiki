---
title: "T5577 MultiWriter"
description: "Write up to three EM4100 keys onto one T5577, read them back, and lock the tag."
pack: extra
category: "RFID"
appid: "t5577_multiwriter"
lastUpdated: false
original: ["https://github.com/Leptopt1los/t5577_multiwriter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter"]
---
# T5577 MultiWriter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_multiwriter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Write up to three EM4100 keys onto one T5577, read them back, and lock the tag.

![T5577 MultiWriter screenshot on Flipper Zero](/pack/screens/t5577_multiwriter.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | RFID |
| **SD path** | `/ext/apps/RFID/t5577_multiwriter.fap` |
| **Author** | @Leptopt1los & (improved by @mishamyte) |
| **Version** | `0.3` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/t5577_multiwriter) |

## How to use

- Open `Apps → RFID → T5577 MultiWriter` and use `Write first key`, `Write second key`, and `Write third key` to write up to three EM4100 `.rfid` keys onto one T5577.
- Run `Check tag` to verify the written blocks and `Test tag` to count 50 frames and confirm all programmed keys broadcast back.
- Manage password protection with `Password`, `Lock tag`, and `Unlock tag` (note: readers requiring consecutive identical frames will reject multi-key tags).

## Pack notes

Verified writes, tag check, reader test & password by mishamyte.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Leptopt1los/t5577_multiwriter)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/t5577_multiwriter)
- [← All Pack Apps](/apps/pack/)
