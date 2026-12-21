---
title: "Frequency Analyzer"
description: "Sub-GHz frequency analyzer extracted from Unleashed firmware with support for external CC1101 modules."
pack: extra
category: "Sub-GHz"
appid: "freq_analyzer_ext"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext"]
---
# Frequency Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/freq_analyzer_ext.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Sub-GHz frequency analyzer extracted from Unleashed firmware with support for external CC1101 modules.

![Frequency Analyzer screenshot on Flipper Zero](/pack/screens/freq_analyzer_ext.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **Subfolder** | `Analyzers` |
| **SD path** | `/ext/apps/Sub-GHz/Analyzers/freq_analyzer_ext.fap` |
| **Author** | bolknote |
| **Version** | `1.3` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/hangman) |

## How to use

- Open `Apps → Sub-GHz → Analyzers → Frequency Analyzer` and key a nearby Sub-GHz transmitter to measure its frequency and signal level.
- Optionally wire an external CC1101 via `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` and `5V GPIO (pin 1)`; custom lists load from `/ext/subghz/assets/setting_user`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/freq_analyzer_ext)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/hangman)
- [← All Pack Apps](/apps/pack/)
