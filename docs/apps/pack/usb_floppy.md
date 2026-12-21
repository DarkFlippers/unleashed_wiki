---
title: "USB Floppy"
description: "Emulates a USB floppy drive (UFI) from a 720K or 1.44M disk image."
pack: extra
category: "USB"
appid: "usb_floppy"
lastUpdated: false
original: ["https://github.com/piersroberts/flipperfloppy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy"]
---
# USB Floppy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_floppy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emulates a USB floppy drive (UFI) from a 720K or 1.44M disk image.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | USB |
| **SD path** | `/ext/apps/USB/usb_floppy.fap` |
| **Author** | piersroberts |
| **Version** | `0.1.3` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/piersroberts/flipperfloppy" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Place exact-size `.img` floppy images (`1,474,560` bytes for 1.44M or `737,280` bytes for 720K) on the SD card.
- Open `Apps → USB → USB Floppy`, set `Transport` (`CBI` first, or `Bulk-Only` if BIOS misses it) and `Write protect` (read-only), then pick `Select disk image`.
- To boot an older PC, load the image first, plug directly into a rear USB port (no hubs), enable USB legacy support, and boot `USB-FDD` or `USB Floppy`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/piersroberts/flipperfloppy)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy)
- [← All Pack Apps](/apps/pack/)
