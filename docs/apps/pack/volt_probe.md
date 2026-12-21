---
title: "Volt Probe"
description: "Voltmeter, fuse tester and power probe for the Flipper Zero GPIO. ADC 0-2.048 V direct, x6/x11 with an external divider. Fuse test is voltage-presence only, not ohms. Tested on real hardware."
pack: extra
category: "GPIO"
appid: "volt_probe"
lastUpdated: false
original: ["https://github.com/Leeak82/Volt-Probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe"]
---
# Volt Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/volt_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Voltmeter, fuse tester and power probe for the Flipper Zero GPIO. ADC 0-2.048 V direct, x6/x11 with an external divider. Fuse test is voltage-presence only, not ohms. Tested on real hardware.

![Volt Probe screenshot on Flipper Zero](/pack/screens/volt_probe.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/volt_probe.fap` |
| **Author** | Anthony Lee |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Leeak82/Volt-Probe" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → GPIO → Testers → Volt Probe` and read `Wiring & Safety` first; test on a known source (e.g., 1.5 V AA on `x1` `PA7`) before vehicle use.
- In `Voltmeter`, use `Up`/`Down` to pick sense pin (`PA7`/`2`, `PA6`/`3`, `PA4`/`4`, `PC3`/`7`, `PC1`/`15`, `PC0`/`16`), `Left`/`Right` for range, and `OK` to hold.
- Ranges: `x1` direct (`0`–`2.048 V`, never exceed `3.3 V` on a pin), `x6` (`10k`+`2k` divider, ~`12.29 V`), `x11` (`10k`+`1k`, ~`22.53 V`).
- For `Fuse Tester` (power OFF, fuse isolated), wire `3V3` (`pin 9`) → `1k` → fuse → `PA7` (`pin 2`) with `10k` pulldown to `GND` (voltage check, not ohms).
- Use `Power Probe` for low-current `5V`/`3.3V`/`PB2` outputs only (3.3V pins max 20 mA; cannot drive motors/lamps).

## Pack notes

GPIO voltmeter (0-2.048V direct, x6/x11 divider), fuse tester & 5V/3.3V/PB2 power probe + exit, ADC/GPIO & UI fixes.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Leeak82/Volt-Probe)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← All Pack Apps](/apps/pack/)
