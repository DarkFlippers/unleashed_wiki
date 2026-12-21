---
title: "CAN Commander"
description: "CAN bus diagnostic and analysis toolkit for external MCP2515/CAN modules: sniff frames, send messages, and inspect bus traffic."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

CAN bus diagnostic and analysis toolkit for external MCP2515/CAN modules: sniff frames, send messages, and inspect bus traffic.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/can_commander.fap` |
| **Author** | MatthewKuKanich |
| **Version** | `2.3` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/MatthewKuKanich/CAN_Commander" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect an ESP32 CAN Commander board (Rabbit Labs dual-bus, or DIY ESP32-S3 + `SN65HVD230` for `CAN0` and optional `MCP2517FD`/`MCP2518FD`/`MCP2515` for `CAN1`) via UART (`TX` 13 / `RX` 14) and `5V` (pin 1).
- Open `Apps → GPIO → CAN Commander` to configure `CAN0`/`CAN1` buses and filters, view live dashboards, send OBD-II requests, or replay/inject CAN frames (one active tool at a time).
- Store `.cfg` settings, DBC decoding profiles (`.dbcprof`), and Smart Injection profiles (`.injprof`) under `/ext/apps_data/can_commander/`.
- The ESP32 firmware also exposes the same tools over USB serial or an optional Wi-Fi TCP CLI (off by default).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/MatthewKuKanich/CAN_Commander)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← All Pack Apps](/apps/pack/)
