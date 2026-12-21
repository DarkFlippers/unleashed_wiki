---
title: "AVR Flasher"
description: "Application for flashing AVR microcontrollers."
pack: base
category: "GPIO"
appid: "avr_isp"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/avr_isp_programmer"]
---
# AVR Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/avr_isp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Application for flashing AVR microcontrollers.

![AVR Flasher screenshot on Flipper Zero](/pack/screens/avr_isp.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `Programmers` |
| **SD path** | `/ext/apps/GPIO/Programmers/avr_isp.fap` |
| **Version** | `1.5` |
| **Official Catalog** | [Official (OFW)](https://lab.flipper.net/apps/avr_isp) |

## How to use

- Open `Apps → GPIO → Programmers → AVR Flasher` and check `Wiring` for the exact ISP pinout before connecting your AVR chip.
- Use `Dump AVR` to back up chip memory, `Flash AVR` to write firmware from the SD card, or `ISP Programmer` for PC-driven flashing.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/avr_isp_programmer)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/avr_isp)
- [← All Pack Apps](/apps/pack/)
