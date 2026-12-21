---
title: "Enhanced Sub-Ghz Chat"
description: "Send text messages over Sub-GHz radio to another Flippers."
pack: extra
category: "Sub-GHz"
appid: "esubghz_chat"
lastUpdated: false
original: ["https://github.com/twisted-pear/esubghz_chat", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat"]
---
# Enhanced Sub-Ghz Chat

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esubghz_chat.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Send text messages over Sub-GHz radio to another Flippers.

![Enhanced Sub-Ghz Chat screenshot on Flipper Zero](/pack/screens/esubghz_chat.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/esubghz_chat.fap` |
| **Author** | @twisted-pear & @xMasterX & more in ReadMe |
| **Version** | `1.6` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/esubghz_chat) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/twisted-pear/esubghz_chat" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Enhanced Sub-Ghz Chat`, pick a key mode (`No encryption`, `Password`, `Hex Key`, `Generate Key`, or `Read Key from NFC`), and enter the frequency in `Hz`.
- Enter a message (or leave blank to open chat view directly); press `Back` to type again and `Right` to display the hex key or share it via NFC to pair another Flipper.
- In chat view, hold `OK` to lock the keyboard and press `Back` three times quickly to unlock (`5V GPIO` pin 1 supported for external RF modules).
- In `No encryption` mode, it interoperates with Flipper's built-in CLI Sub-GHz chat (raw CLI escape sequences will appear in chat).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/twisted-pear/esubghz_chat)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/esubghz_chat)
- [← All Pack Apps](/apps/pack/)
