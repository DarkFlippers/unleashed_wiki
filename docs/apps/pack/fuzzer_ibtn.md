---
title: "iButton Fuzzer"
description: "Fuzzer for ibutton readers."
pack: base
category: "iButton"
appid: "fuzzer_ibtn"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# iButton Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_ibtn.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Fuzzer for ibutton readers.

![iButton Fuzzer screenshot on Flipper Zero](/pack/screens/fuzzer_ibtn.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | iButton |
| **SD path** | `/ext/apps/iButton/fuzzer_ibtn.fap` |
| **Author** | gid9798 xMasterX |
| **Version** | `1.8` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/fuzzer_ibtn) |

## How to use

- Open `Apps → iButton → iButton Fuzzer` and select a protocol (`DS1990` Dallas, `Metakom`, or `Cyfral`) plus a built-in list or `.txt` dictionary in `/ext/ibtnfuzzer`.
- Touch the Flipper iButton contacts to your reader to test default/frequent UIDs and evaluate reader responses.

## Pack notes

original by xMasterX.

## Detailed guide

- [Read the full wiki guide for this app](/ibutton/fuzzer)

## How to get it

Preinstalled in the default Unleashed build and the e build. To install separately, download the Base pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← All Pack Apps](/apps/pack/)
