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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/ZombieDolphin/BadUSB_MSC" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Place DuckyScript `.txt` payloads in `/ext/badusb` and open `Apps → USB → BadUSB MSC` to run a HID keyboard alongside a persistent 8 MiB FAT16 virtual disk (`drive.img`, labeled `BADUSBMSC` on Windows).
- Use `BadUSB` to pick a script and configure keyboard layout (55 `.kl` layouts auto-install without overwriting custom ones), USB identity, or USB/BLE HID transport (MSC drive is USB-only).
- Use `Files` to browse and manage local files on the isolated FAT16 volume; app data lives in `/ext/apps_data/badusb_msc`.
- Safely eject `BADUSBMSC` on the host before closing the app or unplugging USB to prevent virtual disk corruption.

## Pack notes

Composite USB HID BadUSB + isolated FAT16 USB Mass Storage drive with on-device file manager. RAM/OOM, USB HID/MSC stability, FAT16 re-mount, `assets/layouts` & configurable storage name fixes by @xMasterX.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← All Pack Apps](/apps/pack/)
