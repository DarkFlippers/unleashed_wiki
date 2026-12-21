---
title: "[W5500] Ethernet"
description: "Test your Ethernet connection with W5500 module and Flipper."
pack: extra
category: "GPIO"
appid: "eth_troubleshooter"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter"]
---
# [W5500] Ethernet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/eth_troubleshooter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Test your Ethernet connection with W5500 module and Flipper.

![[W5500] Ethernet screenshot on Flipper Zero](/pack/screens/eth_troubleshooter.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/eth_troubleshooter.fap` |
| **Author** | @karasevia & @arag0re & @xMasterX |
| **Version** | `1.2` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/eth_troubleshooter) |

## How to use

- Wire a W5500 Lite module to GPIO: MOSI→`A7`(2), MISO→`A6`(3), CS→`A4`(4), SCK→`B3`(5), RST→`C3`(7), 3V3→pin 9, GND→pin 8/11.
- Plug in an RJ45 cable and open `Apps → GPIO → Testers → [W5500] Ethernet` to set MAC, request a DHCP IP, and ping hosts.
- Configuration and logs are stored as `.txt` files in `/ext/apps_data/eth_troubleshooter/`.

## Pack notes

with fixes by arag0re read more details in ReadMe + SPI and UI fixes by @xMasterX.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/xMasterX/all-the-plugins)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/eth_troubleshooter)
- [← All Pack Apps](/apps/pack/)
