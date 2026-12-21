---
title: "Letter Beacon"
description: "`A letter/number Morse beacon on 125 kHz / 13.56 MHz`."
pack: extra
category: "Tools"
appid: "flipper_letterbeacon"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-rfidbeacon", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_letterbeacon"]
---
# Letter Beacon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_letterbeacon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools</span>
</div>

`A letter/number Morse beacon on 125 kHz / 13.56 MHz`.

![Letter Beacon screenshot on Flipper Zero](/pack/screens/flipper_letterbeacon.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **SD path** | `/ext/apps/Tools/flipper_letterbeacon.fap` |
| **Author** | nmrr |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/nmrr/flipperzero-rfidbeacon" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Letter Beacon`, pick the letters (`A`–`Z`), numbers (`0`–`9`), or symbols, Morse speed, and band (`125 kHz` RFID or `13.56 MHz` NFC).
- Start transmission to emit the Morse beacon through the Flipper Zero's RFID or NFC antenna.
- Typical reception range with a small loop antenna is ~5 m on `125 kHz` (~15 m with an amplified loop) and ~50 m on `13.56 MHz`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/nmrr/flipperzero-rfidbeacon)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_letterbeacon)
- [← All Pack Apps](/apps/pack/)
