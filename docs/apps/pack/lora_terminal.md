---
title: "LoRA_Terminal"
description: "Send and receive messages over an external LoRa UART transceiver module directly from the Flipper Zero."
pack: extra
category: "GPIO"
appid: "lora_terminal"
lastUpdated: false
original: ["https://github.com/aafksab/LORA-Term", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term"]
---
# LoRA_Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lora_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Send and receive messages over an external LoRa UART transceiver module directly from the Flipper Zero.

![LoRA_Terminal screenshot on Flipper Zero](/pack/screens/lora_terminal.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `UART` |
| **SD path** | `/ext/apps/GPIO/UART/lora_terminal.fap` |
| **Author** | aafksab |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/aafksab/LORA-Term" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire your LoRa UART breakout to Flipper GPIO: `TX` (pin 13) → module `RX`, `RX` (pin 14) → module `TX`, and `GND` (pin 8 or 18); avoid powering modules from `3.3V` (pin 9) as it does not support hot-plugging.
- Open `Apps → GPIO → UART → LoRA_Terminal` to set baud rate, read UART log/command output, and send text or fast commands.
- Use the custom console keyboard to enter commands; hold keys to access additional symbols.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/aafksab/LORA-Term)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term)
- [← All Pack Apps](/apps/pack/)
