---
title: "BarCode ScannerE"
description: "Emulates a barcode scanner for testing cash registers. Why buy a scanner when you have a flipper?"
pack: extra
category: "USB"
appid: "bc_scanner"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_bc_scanner_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator"]
---
# BarCode ScannerE

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bc_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emulates a barcode scanner for testing cash registers. Why buy a scanner when you have a flipper?

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | USB |
| **SD path** | `/ext/apps/USB/bc_scanner.fap` |
| **Author** | Igor Danilov |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/bc_scanner) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/polarikus/flipper-zero_bc_scanner_emulator" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect the Flipper over USB (emulates a `19200` baud COM port) or `UART (TX 13 / RX 14)`, then open `Apps → USB → BarCode ScannerE`.
- For file mode, save plain-text barcodes (including GS1/GS control characters) with a `.bc` extension in `/ext/bcscanner`.
- Select a `.bc` file and press `Run` to transmit until the display hits `100%`; press `Run` again to resend or `Back` to exit.
- Also supports an Android companion app (`flipper-zero_bc_scanner_emulator-Android-app`) that scans barcodes/QR via phone camera and relays them over BLE RPC without `.bc` files.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/polarikus/flipper-zero_bc_scanner_emulator)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/bc_scanner)
- [← All Pack Apps](/apps/pack/)
