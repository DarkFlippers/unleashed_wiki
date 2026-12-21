---
title: "Telecrane Control"
description: "Sends forged frames to Telecrane-style 2FSK crane remotes (848.93/850.92 MHz)."
pack: extra
category: "Sub-GHz"
appid: "crane_remote"
lastUpdated: false
original: ["https://github.com/nmatt0/telecrane-contol", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote"]
---
# Telecrane Control

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/crane_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sends forged frames to Telecrane-style 2FSK crane remotes (848.93/850.92 MHz).

![Telecrane Control screenshot on Flipper Zero](/pack/screens/crane_remote.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/crane_remote.fap` |
| **Author** | nmatt0 |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/nmatt0/telecrane-contol" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Telecrane Control` and choose `Sniff RC` (hops channels to capture a live remote's serial), `New RC from Serial`, or `My RCs`.
- Serial format is `C` + channel hex nibble (`C0`–`CF`) + 6 decimal digits for 3 ID bytes (e.g., `C8123456` = ch8); `ch8` (`848.934 MHz`) and `ch9` (`850.918 MHz`) are on-air verified (`1.9843 MHz` steps).
- In `My RCs`, hold `OK` on a command (`start`, `stop`, `up`, `down`, `north`, `south`, `east`, `west`, `aux 1-4`) for hold-to-talk 2FSK transmission; releasing sends a short idle tail (except `STOP`).
- Saved remotes persist in `/ext/apps_data/crane_remote` alongside per-session `debug.log` traces; `5V GPIO` (pin 1) is supported for external RF modules.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/nmatt0/telecrane-contol)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote)
- [← All Pack Apps](/apps/pack/)
