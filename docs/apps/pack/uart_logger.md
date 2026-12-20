---
title: "UART Logger"
description: "Log UART (USART/LPUART) data to SD card in text or hex."
pack: extra
category: "GPIO"
appid: "uart_logger"
lastUpdated: false
original: ["https://github.com/2p4g0/flipper-uart-logger", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger"]
---
# UART Logger

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_logger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Log UART (USART/LPUART) data to SD card in text or hex.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `UART` |
| **SD path** | `/ext/apps/GPIO/UART/uart_logger.fap` |
| **Author** | 2p4g0 |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect your serial device to Flipper UART (`TX` 13 / `RX` 14) or LPUART (`C0`/`C1`).
- Open `Apps → GPIO → UART → UART Logger`, pick text or hex logging options, and select `Start` to record incoming data to `apps_data`.

## Pack notes

Log UART (USART/LPUART) data to `apps_data` in text or hex.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/2p4g0/flipper-uart-logger)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← All Pack Apps](/apps/pack/)
