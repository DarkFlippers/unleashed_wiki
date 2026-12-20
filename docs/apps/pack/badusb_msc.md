---
title: "BadUSB MSC"
description: "BadUSB scripts and isolated USB Mass Storage."
pack: extra
category: "USB"
appid: "badusb_msc"
lastUpdated: false
original: ["https://github.com/ZombieDolphin/BadUSB_MSC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc"]
---
# BadUSB MSC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/badusb_msc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

BadUSB scripts and isolated USB Mass Storage.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | USB |
| **SD path** | `/ext/apps/USB/badusb_msc.fap` |
| **Author** | ZombieDolphin |
| **Version** | `0.1` |
| **Official Catalog** | Not in official catalog |

## How to use

- Put Ducky `.txt` scripts in `/ext/badusb` and open `Apps → USB → BadUSB MSC` to run BadUSB alongside an isolated FAT16 USB Mass Storage drive.
- Set `Connection`, `Keyboard Layout (global)` (`.kl`), `Storage Name`, USB descriptors (`Set Manufacturer/Product Name`), or BLE options in settings.
- Manage files on the isolated FAT16 drive using the on-device file manager; app data lives in `/ext/apps_data/badusb_msc`.

## Pack notes

Composite USB HID BadUSB + isolated FAT16 USB Mass Storage drive with on-device file manager. RAM/OOM, USB HID/MSC stability, FAT16 re-mount, `assets/layouts` & configurable storage name fixes by @xMasterX.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← All Pack Apps](/apps/pack/)
