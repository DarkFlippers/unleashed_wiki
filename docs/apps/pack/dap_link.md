---
title: "DAP Link"
description: "Enables use of Flipper as a debug probe for ARM devices, implements the CMSIS-DAP protocol."
pack: base
category: "GPIO"
appid: "dap_link"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link"]
---
# DAP Link

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dap_link.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Enables use of Flipper as a debug probe for ARM devices, implements the CMSIS-DAP protocol.

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `Programmers` |
| **SD path** | `/ext/apps/GPIO/Programmers/dap_link.fap` |
| **Version** | `1.4` |
| **Official Catalog** | [Official (OFW)](https://lab.flipper.net/apps/dap_link) |

## How to use

- Open `Apps → GPIO → Programmers → DAP Link` and view `Help and Pinout` to wire your ARM target for SWD/JTAG and optional UART.
- Configure `SWC SWD Pins`, `UART Pins`, or `Swap TX RX` to match your board connections.
- Plug Flipper into your computer over USB to use it as a CMSIS-DAP v1/v2 debug probe and USB-UART bridge.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/dap_link)
- [← All Pack Apps](/apps/pack/)
