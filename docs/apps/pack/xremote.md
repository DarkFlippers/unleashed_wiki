---
title: "Cross Remote"
description: "One-Click, sends multiple commands."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

One-Click, sends multiple commands.

![Cross Remote screenshot on Flipper Zero](/pack/screens/xremote.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/xremote.fap` |
| **Author** | Leedave |
| **Version** | `3.5` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/leedave/flipper-zero-cross-remote" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Infrared → Cross Remote`, pick `New Command Chain`, and chain `Infrared` (`.ir` from `/ext/infrared`), `SubGhz` (`.sub`), and `Pause` steps.
- Run or manage saved chains in `/ext/apps_data/xremote` via `Run Saved Command` or `Edit / Delete Command`.
- Configure `IR time ms`, `SubG. time ms` (encoded signals only; RAW plays in full), `Loop transmit`, `LED FX`, and `External IR & 5V on GPIO` (`pin 1`) in Settings.
- Warning: moving, renaming, or deleting referenced `.sub` files breaks Sub-GHz steps in existing command chains.

## Pack notes

One-click macro remote: sends multiple IR/Sub-GHz commands.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/leedave/flipper-zero-cross-remote)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← All Pack Apps](/apps/pack/)
