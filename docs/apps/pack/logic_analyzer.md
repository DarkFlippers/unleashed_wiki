---
title: "Logic Analyzer"
description: "Use flipper as Openbench Logic Sniffer (ols) logic analyzer in PulseView."
pack: extra
category: "GPIO"
appid: "logic_analyzer"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-logic_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer"]
---
# Logic Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/logic_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Use flipper as Openbench Logic Sniffer (ols) logic analyzer in PulseView.

![Logic Analyzer screenshot on Flipper Zero](/pack/screens/logic_analyzer.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/logic_analyzer.fap` |
| **Author** | @g3gg0 |
| **Version** | `1.0` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/logic_analyzer) |

## How to use

- Wire up to 8 digital channels (`C0` as channel 0, `C1` as channel 1, through `A7` as channel 7) and connect Flipper to your computer via USB.
- Open `Apps → GPIO → Testers → Logic Analyzer`, then add an `Openbench Logic Sniffer (ols)` device in PulseView on the second Flipper serial port.
- Arm a one-shot capture (up to 16,384 samples) in PulseView; reopen the capture window between runs if needed.

## Pack notes

How to use.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/g3gg0/flipper-logic_analyzer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/logic_analyzer)
- [← All Pack Apps](/apps/pack/)
