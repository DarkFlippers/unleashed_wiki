---
title: "Subghz Rolling Flaws"
description: "Rolling code receiver (version 1.5), used to learn about rolling code flaws.."
pack: base
category: "Sub-GHz"
appid: "rolling_flaws"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws"]
---
# Subghz Rolling Flaws

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rolling_flaws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Rolling code receiver (version 1.5), used to learn about rolling code flaws..

![Subghz Rolling Flaws screenshot on Flipper Zero](/pack/screens/rolling_flaws.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/rolling_flaws.fap` |
| **Author** | CodeAllNight & jamisonderek |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Subghz Rolling Flaws` (educational rolling-code simulator) and open `Config` to set `Frequency`, `Protocol`, `Replay attack`, `Window [next]`, and `Window [future]`.
- Select `Sync Remote` to pair a test remote, then use `Receive Signals` to test Replay, Cloning, Window-Next, Future (2 adjacent codes), Rollback, KGB, and ENC00 KeeLoq flaws.
- Use `Transmit Signal` or `Reset count to 0` between learning scenarios.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws)
- [← All Pack Apps](/apps/pack/)
