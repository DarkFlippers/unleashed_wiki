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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/g3gg0/flipper-logic_analyzer" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire up to 8 digital channels (`C0` ch0, `C1` ch1, `C3` ch2, `B2` ch3, `B3` ch4, `A4` ch5, `A6` ch6, `A7` ch7) and connect Flipper to your PC over USB.
- Open `Apps → GPIO → Testers → Logic Analyzer`, then add an `Openbench Logic Sniffer (ols)` device in PulseView on the second Flipper serial port (or run `pulseview -d ols:conn=/dev/ttyACM1`).
- Arm a one-shot capture (up to `16,384` samples, ~100 kHz range; any defined trigger fires on signal change) and close/reopen the PulseView capture window between runs.

## Pack notes

How to use.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/g3gg0/flipper-logic_analyzer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/logic_analyzer)
- [← All Pack Apps](/apps/pack/)
