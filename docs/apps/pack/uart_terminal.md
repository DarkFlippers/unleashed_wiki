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

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/cool4uma/UART_Terminal/tree/main" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire UART crossover: Flipper `pin 13` (`TX`) → device `RX`, `pin 14` (`RX`) → device `TX`, and `pin 8`/`18` (`GND`) → `GND` (avoid hot-plugging power from `3V3` `pin 9`).
- Open `Apps → GPIO → UART → UART Terminal`, configure baud rate and UART pins, and monitor incoming logs in text or hex mode.
- Send text, AT, fast, or raw hex commands using the built-in console keyboard (hold keys to type extra symbols).

## Pack notes

New mode, other improvements by @rnadyrshin.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/uart_terminal)
- [← All Pack Apps](/apps/pack/)
