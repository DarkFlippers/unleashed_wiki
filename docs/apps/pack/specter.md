---
title: "Specter"
description: "Counter-surveillance bug-sweep: passively senses active 13.56 MHz NFC reader/skimmer fields nearby (hidden POS skimmers, rogue door readers) using the onboard NFC chip."
pack: extra
category: "NFC"
appid: "specter"
lastUpdated: false
original: ["https://github.com/at0m-b0mb/Specter-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter"]
---
# Specter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/specter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Counter-surveillance bug-sweep: passively senses active 13.56 MHz NFC reader/skimmer fields nearby (hidden POS skimmers, rogue door readers) using the onboard NFC chip.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/specter.fap` |
| **Author** | at0m-b0mb |
| **Version** | `3.1.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/specter) |

## How to use

- Open `Apps → NFC → Specter` and run `Sweep - find it` to passively sense active 13.56 MHz fields, or `Fingerprint - type` to classify a reader.
- Tune `Sensitivity`, `Survey time`, `Meter scale`, and alert modes (`Sound`, `Vibrate`, `LED`, `Stealth`) for your sweep.
- Enable `Save findings` to log detections to `/ext/apps_data/specter/logbook.csv` and `logbook.txt`, or wipe history with `Clear logbook...`.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/specter)
- [← All Pack Apps](/apps/pack/)
