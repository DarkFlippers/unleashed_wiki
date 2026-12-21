---
title: "Theme Manager"
description: "Manage dolphin animation themes from SD card."
pack: extra
category: "Tools"
appid: "theme_manager"
lastUpdated: false
original: ["https://github.com/Hoasker/flipper-theme-manager", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-theme-manager"]
---
# Theme Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/theme_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools</span>
</div>

Manage dolphin animation themes from SD card.

![Theme Manager screenshot on Flipper Zero](/pack/screens/theme_manager.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **SD path** | `/ext/apps/Tools/theme_manager.fap` |
| **Author** | Hoasker |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/theme_manager) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Hoasker/flipper-theme-manager" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Place theme folders in `/ext/animation_packs/` (Pack `[P]` with `manifest.txt`, Anim Pack `[A]` with `Anims/`, or Single `[S]` with `meta.txt` + `frame_*.bm`).
- Open `Apps → Tools → Theme Manager` to inspect animated previews, size, and validation (invalid packs show `[!P]` and cannot be applied).
- Press `Up` on a theme's Info screen to toggle favorites (`*`), delete unwanted packs, or apply a theme into `/ext/dolphin/`.
- Applying auto-backs up `/ext/dolphin/` and starts a 5-second reboot countdown (choose `Later` to cancel); use `Restore Previous` to revert.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Hoasker/flipper-theme-manager)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-theme-manager)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/theme_manager)
- [← All Pack Apps](/apps/pack/)
