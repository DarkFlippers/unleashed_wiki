---
title: "Pot Tester"
description: "Test passive potentiometers and analyse their electrical response."
pack: extra
category: "GPIO"
appid: "gbhobbytech_pot_tester"
lastUpdated: false
original: ["https://github.com/gbhobbytech/flipper-pot-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester"]
---
# Pot Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_pot_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Test passive potentiometers and analyse their electrical response.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Author** | Enlighten Tech |
| **Official Catalog** | Not in official catalog |

## How to use

- Connect a passive potentiometer to Flipper `B2` (pin 6, pull-up), `C3` (pin 7, ADC), and GND.
- Open `Apps → GPIO → Testers → Pot Tester` to view the live position dial, run 3-pass sweep analysis, and identify resistance and taper.
- Calibrate against a reference resistor; calibration data is stored in `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Pack notes

Passive potentiometer tester (PB2 pull-up + PC3 ADC) - live position dial, 3-pass sweep analysis, resistance/taper ID and reference resistor calibration.

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/gbhobbytech/flipper-pot-tester)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← All Pack Apps](/apps/pack/)
