---
title: "Pulse BPM"
description: "Tap along a pulse to measure heart rate; live BPM, locks after 20 seconds."
pack: extra
category: "Tools"
appid: "pulse_bpm"
lastUpdated: false
original: ["https://github.com/alaviation/flipper-pulse", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pulse_bpm"]
---
# Pulse BPM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pulse_bpm.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools / Timers</span>
</div>

Tap along a pulse to measure heart rate; live BPM, locks after 20 seconds.

![Pulse BPM screenshot on Flipper Zero](/pack/screens/pulse_bpm.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **Subfolder** | `Timers` |
| **SD path** | `/ext/apps/Tools/Timers/pulse_bpm.fap` |
| **Author** | iz1poz |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/pulse_bpm) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/alaviation/flipper-pulse" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Timers → Pulse BPM`, feel a pulse at the wrist or neck, and press `OK` on the first beat to start the 20-second timer.
- Tap `OK` on each beat to update live BPM (taps closer than 250 ms are ignored for debounce); the reading locks automatically at 20 seconds.
- Once locked, press `OK` to start over or `Back`/`Left` to exit (timing aid only, not a medical device).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/alaviation/flipper-pulse)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pulse_bpm)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/pulse_bpm)
- [← All Pack Apps](/apps/pack/)
