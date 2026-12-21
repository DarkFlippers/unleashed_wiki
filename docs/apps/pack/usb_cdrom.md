---
title: "USB CD-ROM"
description: "Emulates a USB CD/DVD-ROM drive from .iso images on the SD card."
pack: extra
category: "USB"
appid: "usb_cdrom"
lastUpdated: false
original: ["https://github.com/piersroberts/flippercd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom"]
---
# USB CD-ROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_cdrom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emulates a USB CD/DVD-ROM drive from .iso images on the SD card.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | USB |
| **SD path** | `/ext/apps/USB/usb_cdrom.fap` |
| **Author** | piersroberts |
| **Version** | `0.1.2` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/piersroberts/flippercd" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Place plain 2048-byte-sector `.iso` images under 4 GB on the SD card (`.bin`/`.cue`, `.nrg`, `.mdf`, and audio CDs are unsupported).
- Open `Apps → USB → USB CD-ROM`, optionally override `Disc type` (images >912 MB default to DVD-ROM), choose `Insert disc`, and connect via USB.
- Press `OK` to eject (or hold `OK` to force-eject when `Locked` by BIOS/DOS), press `OK` again to swap `.iso` files live, and press `Back` to disconnect.
- To boot a PC, select the `.iso` first, plug directly into a rear USB port (no hubs), and pick `USB CDROM` or `USB CD/DVD` in the boot menu.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/piersroberts/flippercd)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom)
- [← All Pack Apps](/apps/pack/)
