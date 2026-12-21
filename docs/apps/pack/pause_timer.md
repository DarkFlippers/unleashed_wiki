---
title: "Pause Timer"
description: "Pause your show when the ad break ends."
pack: extra
category: "Infrared"
appid: "pause_timer"
lastUpdated: false
original: ["https://github.com/Matt-London/pause_timer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pause_timer"]
---
# Pause Timer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pause_timer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

Pause your show when the ad break ends.

![Pause Timer screenshot on Flipper Zero](/pack/screens/pause_timer.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/pause_timer.fap` |
| **Author** | Matt-London |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/pause_timer) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Matt-London/pause_timer" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Infrared → Pause Timer` and press `LEARN` to record an IR command (such as pause or power off) from your remote (not persisted across runs).
- Enter the countdown duration and press `START`; keep the Flipper IR LED aimed at your TV/media device so it transmits when the timer expires.
- Supports `5V` GPIO (pin 1) power when using an external IR transmitter.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Matt-London/pause_timer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pause_timer)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/pause_timer)
- [← All Pack Apps](/apps/pack/)
