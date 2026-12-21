---
title: "Timed Remote"
description: "Send IR commands after timed duration."
pack: extra
category: "Infrared"
appid: "timed_remote"
lastUpdated: false
original: ["https://github.com/anders-dc/timed-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/timed-remote"]
---
# Timed Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/timed_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

Send IR commands after timed duration.

![Timed Remote screenshot on Flipper Zero](/pack/screens/timed_remote.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/timed_remote.fap` |
| **Author** | A. Damsgaard |
| **Version** | `0.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/timed_remote) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/anders-dc/timed-remote" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Infrared → Timed Remote` and pick a saved `.ir` file and signal from `/ext/infrared/`.
- Choose `Countdown` (`HH:MM:SS` delay) or `Scheduled` (specific time of day), and set `Repeat` (`Off`, `Unlimited`, or `1`–`99` in Countdown mode).
- Select `>> Start Timer <<` and keep the IR LED aimed at the target; press `Back` anytime to cancel.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/anders-dc/timed-remote)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/timed-remote)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/timed_remote)
- [← All Pack Apps](/apps/pack/)
