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

- Connect a YRM100X UHF RFID module to Flipper UART (`TX` 13 / `RX` 14) and 5V (pin 1).
- Open `Apps → GPIO → UHF → YRM100X_PRO`, adjust `Configure`, then run `Read (Single)`, `Read (Multi)`, `Read Full`, or `Read Forever`.
- Use `Get Info Bank on Tag`, `Check TAG Rewritable`, and `Saved Dumps` to write, clone, lock, or kill tags; data saves in `/ext/apps_data/yrm100x_pro/`.

## Pack notes

UHF RFID read, write, clone, lock and kill toolkit for the YRM100X module.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/yrm100x_pro)
- [← All Pack Apps](/apps/pack/)
