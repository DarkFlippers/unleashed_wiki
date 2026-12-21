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

![Specter screenshot on Flipper Zero](/pack/screens/specter.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/specter.fap` |
| **Author** | at0m-b0mb |
| **Version** | `3.1.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/specter) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/at0m-b0mb/Specter-FlipperZero" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → Specter` to passively detect active 13.56 MHz NFC fields without transmitting.
- Choose `Sweep` to pinpoint a reader, `Fingerprint` to classify its behavior, `Site Survey` for a room check, or `Watch Mode` for unattended monitoring.
- Tune `Sensitivity`, `Survey time`, `Meter scale`, and alerts (`Sound`, `Vibrate`, `LED`, `Stealth`) to fit your environment.
- Enable `Save findings` to log detections to `/ext/apps_data/specter/logbook.csv` and `logbook.txt`, or clear them with `Clear logbook...`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/specter)
- [← All Pack Apps](/apps/pack/)
