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

![Seos Compatible screenshot on Flipper Zero](/pack/screens/seos.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/bettse/seos_compatible" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → Access → Seos Compatible` and choose `Read NFC`, `Start BLE Reader`, `Saved`, or `Saved (Seader)`.
- Run `NFC Emulate`, `BLE Emulate Central`, `BLE Emulate Peripheral`, `Write`, or `Inspect` on a loaded credential.
- Defaults to all-zero keys (`00`) and ADF OID `030107090000000000`; place `keys.txt` in `/ext/apps_data/seos/` to auto-load custom keys.
- Add extra `*_keys.txt` sets in `/ext/apps_data/seos/` and pick them with Key Switcher; Seader `.txt` files load from `/ext/apps_data/seader`.
- For external hardware, wire `UART` (`TX` pin 13 / `RX` pin 14) or `LPUART` (`C0` / `C1`) with `5V` GPIO (`pin 1`).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/bettse/seos_compatible)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/seos)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/seos)
- [← All Pack Apps](/apps/pack/)
