---
title: "DCF77 Transmitter"
description: "Radio clock emulator lab with DCF77, MSF, WWVB, JJY and others, plus many debugging features."
pack: extra
category: "Tools"
appid: "dcf77"
lastUpdated: false
original: ["https://github.com/arha/flipper-dcf77", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77"]
---
# DCF77 Transmitter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools / Clocks</span>
</div>

Radio clock emulator lab with DCF77, MSF, WWVB, JJY and others, plus many debugging features.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **Subfolder** | `Clocks` |
| **SD path** | `/ext/apps/Tools/Clocks/dcf77.fap` |
| **Author** | @arha |
| **Version** | `2.0` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/dcf77) |

## How to use

- Open `Apps → Tools → Clocks → DCF77 Transmitter`, choose a time signal (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF`, or `HBG`) in `Signal & LF`, and hit `Start`.
- Use `Advanced` to configure `Time warp` (pause, reverse, or scale time speed), `Tx Ratio`, or custom LF frequency (`20–200 kHz`).
- Enable `SubGHz` or `Debug` outputs (configurable GPIO baseband/RF, LED, buzzer); settings save under `/ext/apps_data/dcf77`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/arha/flipper-dcf77)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/dcf77)
- [← All Pack Apps](/apps/pack/)
