---
title: "FN Tester"
description: "Tester for fiscal drives (FN/FN-M) of Russian cash registers."
pack: extra
category: "GPIO"
appid: "fn_test"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_fn_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test"]
---
# FN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fn_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Tester for fiscal drives (FN/FN-M) of Russian cash registers.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Author** | Igor Danilov |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/fn_test) |

## How to use

- Open `Apps → GPIO → Testers → FN Tester` and follow the on-screen wiring diagram to connect an FN/FN-M fiscal drive over UART (`TX` 13 / `RX` 14) or LPUART (`C0`/`C1`).
- Inspect drive identity, fiscal status, and lifetime counters on screen; settings save to `/ext/apps_data/fn_test/settings.txt`.

## Pack notes

Bench tester for fiscal drives (FN/FN-M) of Russian cash registers over UART - identity, fiscal status, lifetime counters and an on-screen wiring diagram.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/polarikus/flipper-zero_fn_tester)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/fn_test)
- [← All Pack Apps](/apps/pack/)
