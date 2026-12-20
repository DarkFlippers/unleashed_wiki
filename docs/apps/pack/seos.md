---
title: "Seos Compatible"
description: "Seos compatible reader/emulator."
pack: extra
category: "NFC"
appid: "seos"
lastUpdated: false
original: ["https://github.com/bettse/seos_compatible", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos"]
---
# Seos Compatible

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/seos.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Seos compatible reader/emulator.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **Subfolder** | `Access` |
| **SD path** | `/ext/apps/NFC/Access/seos.fap` |
| **Author** | bettse |
| **Version** | `1.4` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/seos) |

## How to use

- Open `Apps → NFC → Access → Seos Compatible` and choose `Read NFC`, `Start BLE Reader`, `Saved`, or `Saved (Seader)`.
- Run `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write`, or `Inspect` on a loaded credential.
- For external hardware, wire `UART (TX 13 / RX 14)` or `LPUART (C0 / C1)` with `5V GPIO (pin 1)`; Seader `.txt` files load from `/ext/apps_data/seader`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/bettse/seos_compatible)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/seos)
- [← All Pack Apps](/apps/pack/)
