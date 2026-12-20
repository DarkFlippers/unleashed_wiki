---
title: "NFC Canary"
description: "Passive NFC skim detector: alarms when a reader interrogates the device."
pack: extra
category: "NFC"
appid: "nfc_canary"
lastUpdated: false
original: ["https://github.com/antitree/nfc_canary", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary"]
---
# NFC Canary

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_canary.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Passive NFC skim detector: alarms when a reader interrogates the device.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/nfc_canary.fap` |
| **Author** | antitree |
| **Version** | `0.2` |
| **Official Catalog** | Not in official catalog |

## How to use

- Open `Apps → NFC → NFC Canary` and keep the Flipper Zero where you want to watch for active NFC readers.
- Wait for an alarm whenever an external reader interrogates the device; events are logged to `/ext/apps_data/nfc_canary/events.csv`.

## Pack notes

Passive NFC skim detector - alarms when a reader interrogates the device.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/antitree/nfc_canary)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← All Pack Apps](/apps/pack/)
