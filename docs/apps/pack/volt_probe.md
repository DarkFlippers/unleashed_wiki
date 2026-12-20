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

- Open `Apps → GPIO → Testers → Volt Probe` and read `Wiring & Safety` first (ADC supports 0–2.048V direct, or x6/x11 via an external divider).
- Select `Voltmeter` to measure voltage, `Fuse Tester` for voltage-presence checks (not ohms), or `Power Probe` for 5V/3.3V/PB2 output.

## Pack notes

GPIO voltmeter (0-2.048V direct, x6/x11 divider), fuse tester & 5V/3.3V/PB2 power probe + exit, ADC/GPIO & UI fixes.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/Leeak82/Volt-Probe)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← All Pack Apps](/apps/pack/)
