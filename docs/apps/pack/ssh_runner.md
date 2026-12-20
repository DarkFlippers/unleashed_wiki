---
title: "SSH Runner"
description: "Run SSH commands and SD-card scripts through an ESP32-S3 + W5500 (LAN/WiFi) add-on board."
pack: extra
category: "GPIO"
appid: "ssh_runner"
lastUpdated: false
original: ["https://scx.tw/links", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner"]
---
# SSH Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssh_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Run SSH commands and SD-card scripts through an ESP32-S3 + W5500 (LAN/WiFi) add-on board.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `ESP32` |
| **SD path** | `/ext/apps/GPIO/ESP32/ssh_runner.fap` |
| **Author** | SeanChangX |
| **Version** | `0.3` |
| **Official Catalog** | Not in official catalog |

## How to use

- Attach an ESP32-S3 + W5500 (LAN/Wi-Fi) add-on board via UART (`TX` 13 / `RX` 14).
- Open `Apps → GPIO → ESP32 → SSH Runner`, set `Transport`, `Protocol`, `Auth`, and `Host Key` / `Trusted Keys`, then select `Connect`.
- Store host `.conf` profiles and SD-card scripts in `/ext/apps_data/ssh_runner`, or run `Link Test 1 MiB` to test throughput.

## Pack notes

SSH client over LAN or 2.4GHz WiFi through an ESP32-S3 + W5500 add-on board - saved hosts, key/password auth, host-key pinning and SD-card scripts.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://scx.tw/links)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← All Pack Apps](/apps/pack/)
