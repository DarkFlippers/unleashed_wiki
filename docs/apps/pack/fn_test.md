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

![FN Tester screenshot on Flipper Zero](/pack/screens/fn_test.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Author** | Igor Danilov |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/fn_test) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/polarikus/flipper-zero_fn_tester" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect an FN/FN-M fiscal drive to Flipper UART: `TX` (pin 13), `RX` (pin 14), `GND`, and `+3.3V` (or LPUART `C0`/`C1`); expansion detection is disabled while running while USB logging stays active.
- Open `Apps → GPIO → Testers → FN Tester` (choose EN/RU on first run or via `Language / Язык`; saved in `/ext/apps_data/fn_test/settings.txt`) and view the built-in pinout diagram if needed.
- Read FN serial, lifecycle stage, shift/receipt numbers, OFD status, FFD versions, MGM vs production type, 5-year/30-day memory remaining, and warning flags.
- Navigate results with `Up`/`Down` (lines), `Left`/`Right` (pages or confirm buttons), `OK` (open/confirm), and `Back` (return); MGM test-drive wipe (`60 16`) requires confirmation and cannot be aborted (~30 s).

## Pack notes

Bench tester for fiscal drives (FN/FN-M) of Russian cash registers over UART - identity, fiscal status, lifetime counters and an on-screen wiring diagram.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/polarikus/flipper-zero_fn_tester)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/fn_test)
- [← All Pack Apps](/apps/pack/)
