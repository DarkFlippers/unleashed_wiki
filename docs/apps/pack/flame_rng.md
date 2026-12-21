---
title: "Flame RNG"
description: "An RNG intended for use with flames and other IR sources."
pack: extra
category: "Infrared"
appid: "flame_rng"
lastUpdated: false
original: ["https://github.com/OrionW06/Flame-RNG", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng"]
---
# Flame RNG

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flame_rng.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

An RNG intended for use with flames and other IR sources.

![Flame RNG screenshot on Flipper Zero](/pack/screens/flame_rng.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/flame_rng.fap` |
| **Author** | OrionW06 |
| **Version** | `0.3` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/flame_rng) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/OrionW06/Flame-RNG" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Infrared → Flame RNG` and aim the Flipper IR receiver at a flame (such as a lighter) or another varying IR source.
- Sample IR fluctuations using the on-screen controls to generate random values written under `/ext/random_gen`.
- Proof-of-concept tool only: IR entropy collected from a flame is too limited for cryptographic or security-critical use.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/OrionW06/Flame-RNG)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flame_rng)
- [← All Pack Apps](/apps/pack/)
