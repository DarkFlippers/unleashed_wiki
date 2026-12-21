---
title: "Simultaneous UHF RFID Reader"
description: "Simultaneous UHF RFID Reader that supports the M6E Nano, M7E Hecto, and YRM1000 series Readers. Read up to 150 UHF tags per second [Using ThingMagic Readers]!"
pack: extra
category: "GPIO"
appid: "simultaneous_rfid_reader"
lastUpdated: false
original: ["https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader"]
---
# Simultaneous UHF RFID Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/simultaneous_rfid_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Simultaneous UHF RFID Reader that supports the M6E Nano, M7E Hecto, and YRM1000 series Readers. Read up to 150 UHF tags per second [Using ThingMagic Readers]!

![Simultaneous UHF RFID Reader screenshot on Flipper Zero](/pack/screens/simultaneous_rfid_reader.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `UHF` |
| **SD path** | `/ext/apps/GPIO/UHF/simultaneous_rfid_reader.fap` |
| **Author** | @RileyHaffner |
| **Version** | `1.1.2` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/simultaneous_rfid_reader) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect an M6E Nano, M7E Hecto, or YRM1000 UHF reader to Flipper UART (`TX` pin 13 / `RX` pin 14) and `5V` (`pin 1`).
- Open `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, adjust `Configure`, and run `Read` (M6E/M7E read up to 150 tags/s and cycle multiple tags).
- Inspect scrolling EPC, TID, User, and Reserved bank data, or manage tags in `Saved` (`Tag Data`, `Write`, `Lock`, `Kill`, `Rename`, `Delete`).
- Saved tags store in `/ext/apps_data/simultaneous_rfid_reader/`; TID writes fail on locked tags, and lock/kill are limited on M6E/M7E.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← All Pack Apps](/apps/pack/)
