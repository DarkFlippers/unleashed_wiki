---
title: "MagSpoof"
description: "Enables wireless transmission of magstripe data."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Enables wireless transmission of magstripe data.

![MagSpoof screenshot on Flipper Zero](/pack/screens/magspoof.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/magspoof.fap` |
| **Author** | Zachary Weiss |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/magspoof) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/zacharyweiss/magspoof_flipper" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect a MagSpoof H-bridge/coil TX board (e.g., Multi Pass, flipspoof, Electronic Cats Magspoof; emulates only, does not read) to default GPIO `A7`, `A6`, `A4` (remappable) and `5V` (pin 1) as needed.
- First launch creates `/ext/apps_data/magspoof/` with sample `.mag` templates (also reads `/ext/mag` or `/ext/magspoof`); open `Apps → GPIO → MagSpoof`.
- Configure `Input pin`, `Output pin`, `TX via` (GPIO or experimental internal RFID/NFC/RF/Piezo), `Clock`, `Track`, `Reverse`, `Repeat`, and `Interpacket`, then select `Emulate`.
- Position the corner of the coil directly over the reader's read-head and experiment with slight angle/depth changes on shielded readers.

## Pack notes

Read mode by hummusec - + GPIO & Power fixes.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/zacharyweiss/magspoof_flipper)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/magspoof)
- [← All Pack Apps](/apps/pack/)
