---
title: "YRM100X_PRO"
description: "UHF RFID reader, writer, clone and tag toolkit."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

UHF RFID reader, writer, clone and tag toolkit.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `UHF` |
| **SD path** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Author** | @AlexeySmirnov74 |
| **Version** | `1.7` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/yrm100x_pro) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/AlexeySmirnov74/YRM100X_PRO" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire a YRM100/YRM100X UHF module over 5-wire USART (crossed `TX`/`RX` on `pin 13`/`14`, `VCC` on `pin 1` `5V`).
- Open `Apps → GPIO → UHF → YRM100X_PRO`, set reader options in `Configure`, and run `Read (Single)`, `Read (Multi)`, `Read Full`, or `Read Forever`.
- Use `Get Info Bank on Tag`, `Check TAG Rewritable`, and `Saved Dumps` (`/ext/apps_data/yrm100x_pro/`) to inspect, edit, lock, kill, or selectively clone EPC, TID, User, and Reserved banks.
- Run `Test UMI Auto` to learn reversible `PC3000`/`PC3400` markers for supported TID models; Clone probes target bank sizes, verifies writes, and rolls back on failure.

## Pack notes

UHF RFID read, write, clone, lock and kill toolkit for the YRM100X module.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/yrm100x_pro)
- [← All Pack Apps](/apps/pack/)
