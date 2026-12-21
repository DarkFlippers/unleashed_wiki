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

![UART Logger screenshot on Flipper Zero](/pack/screens/uart_logger.png)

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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/2p4g0/flipper-uart-logger" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire 3.3V-logic UART: USART device `TX`→`pin 14` (`RX`) & `RX`→`pin 13` (`TX`), or LPUART `TX`→`pin 16` & `RX`→`pin 15`, plus `GND` (`pin 8` or `18`).
- Open `Apps → GPIO → UART → UART Logger` and set `Baudrate` (`9600`–`921600`, default `115200`), `Pins`, `Mode` (`Text` or 16-byte `Hex`), and `Save in` folder.
- Select `Start` to begin auto-recording to `/ext/apps_data/uart_logger/log_YYYYMMDD_HHMMSS.txt` (or your chosen SD folder).
- On the log screen, press `OK` to pause/resume, `Up`/`Down` to scroll history, and `Back` to stop and choose whether to keep the file.

## Pack notes

Log UART (USART/LPUART) data to `apps_data` in text or hex.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/2p4g0/flipper-uart-logger)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uart_logger)
- [← All Pack Apps](/apps/pack/)
