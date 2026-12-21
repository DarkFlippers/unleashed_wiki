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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/SeanChangX/flipper-ssh-runner" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Attach an ESP32-S3 + W5500 add-on (or Waveshare ESP32-S3-ETH) running SSH Runner firmware via UART (`TX` pin 13 / `RX` pin 14).
- Open `Apps → GPIO → ESP32 → SSH Runner` and set Ethernet or 2.4 GHz Wi-Fi (`Transport`, DHCP/static), `Auth`, and `Host Key` pinning (`prompt`/`strict`/`off`).
- Authenticate with password or Ed25519/ECDSA/RSA keys (generated on-device or from SD) and run one-liners, saved commands, or SD scripts.
- Store host `.conf` profiles and scripts in `/ext/apps_data/ssh_runner` (or edit via the `sshrunner` USB companion); run `Link Test 1 MiB` for throughput.

## Pack notes

SSH client over LAN or 2.4GHz WiFi through an ESP32-S3 + W5500 add-on board - saved hosts, key/password auth, host-key pinning and SD-card scripts.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://scx.tw/links)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← All Pack Apps](/apps/pack/)
