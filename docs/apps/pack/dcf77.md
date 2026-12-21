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

![DCF77 Transmitter screenshot on Flipper Zero](/pack/screens/dcf77.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/arha/flipper-dcf77" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Clocks → DCF77 Transmitter`, pick a protocol (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF`, or `HBG`) under `Signal & LF`, and select `Start`.
- Use `Advanced` for `Time warp` (pause, reverse, or scale minutes per real second), `Tx Ratio` (`x/y` frames to simulate poor reception), or custom LF frequency (`20–200 kHz`).
- Internal LF range at `77.5 kHz` is very weak; try `125 kHz` (Flipper resonant frequency) close to the clock, or attach a tuned ferrite rod/transistor driver to the GPIO RF output.
- Enable `SubGHz` (audible on a handheld radio) or `Debug` outputs (configurable GPIO baseband/RF, LED, buzzer); settings save in `/ext/apps_data/dcf77`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/arha/flipper-dcf77)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/dcf77)
- [← All Pack Apps](/apps/pack/)
