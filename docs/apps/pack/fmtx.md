---
title: "FM TX"
description: "Experimental MP3 audio over CC1101 FM."
pack: extra
category: "Sub-GHz"
appid: "fmtx"
lastUpdated: false
original: ["https://github.com/yo3gnd/fmtx", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmtx"]
---
# FM TX

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmtx.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Experimental MP3 audio over CC1101 FM.

![FM TX screenshot on Flipper Zero](/pack/screens/fmtx.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/fmtx.fap` |
| **Author** | @yo3gnd |
| **Version** | `0.0.10` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/fmtx) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/yo3gnd/fmtx" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → FM TX`, pick an `.mp3` via `Choose file` or connect USB to stream `48 kHz` mono USB audio from a host.
- Set `Transmit frequency` under `Settings` and select `Start` to broadcast via the internal CC1101 or an external transmitter.
- Tune a handheld radio or walkie-talkie to the same frequency to listen (proof-of-concept FSK/PDM FM modulation).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/yo3gnd/fmtx)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmtx)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/fmtx)
- [← All Pack Apps](/apps/pack/)
