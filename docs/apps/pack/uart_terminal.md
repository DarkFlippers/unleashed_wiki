---
title: "UART Terminal"
description: "Control various devices via the Flipper Zero UART interface."
pack: base
category: "GPIO"
appid: "uart_terminal"
lastUpdated: false
original: ["https://github.com/cool4uma/UART_Terminal/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal"]
---
# UART Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Control various devices via the Flipper Zero UART interface.

![UART Terminal screenshot on Flipper Zero](/pack/screens/uart_terminal.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `UART` |
| **SD path** | `/ext/apps/GPIO/UART/uart_terminal.fap` |
| **Author** | @cool4uma & @rnadyrshin & (some fixes by @xMasterX) |
| **Version** | `1.7` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/uart_terminal) |

## How to use

- Wire your serial device to Flipper UART (`TX 13` / `RX 14` or the alternate UART pin pair) and `GND`.
- Open `Apps → GPIO → UART → UART Terminal`, choose baud rate and UART pins, and read live data in text or hex mode.
- Transmit text commands, AT commands, fast commands, or raw hex binary packets directly from the terminal.

## Pack notes

New mode, other improvements by @rnadyrshin.

## How to get it

Preinstalled in the default Unleashed build and the e build. To install separately, download the Base pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/uart_terminal)
- [← All Pack Apps](/apps/pack/)
