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

![NFC Canary screenshot on Flipper Zero](/pack/screens/nfc_canary.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/nfc_canary.fap` |
| **Author** | antitree |
| **Version** | `0.2` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/antitree/nfc_canary" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → NFC Canary` to passively monitor for active 13.56 MHz NFC readers (never transmits; passive cards/tags will not trigger it).
- On launch, press `OK` → `OK` to audition the alert, then press `Back` to arm and keep the Flipper in your pocket or bag.
- Test detection by holding an unlocked NFC-enabled phone against the back of the Flipper.
- Detected reader events are logged automatically to `/ext/apps_data/nfc_canary/events.csv`.

## Pack notes

Passive NFC skim detector - alarms when a reader interrogates the device.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/antitree/nfc_canary)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← All Pack Apps](/apps/pack/)
