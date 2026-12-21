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

![Pot Tester screenshot on Flipper Zero](/pack/screens/gbhobbytech_pot_tester.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Author** | Enlighten Tech |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/gbhobbytech/flipper-pot-tester" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect an isolated, unpowered potentiometer to pin `6` (`PB2`, outer/VCC), pin `7` (`PC3`, wiper), and pin `8` (`GND`, outer/GND) — never apply external voltage or connect powered/digital modules.
- Open `Apps → GPIO → Testers → Pot Tester` and double-press `OK` on the main menu for the wiring guide (`Left`/`Right` navigates Help).
- Choose `Live Test` (capture end stops, live position/ADC; hold `OK` to recalibrate), `Sweep Analysis` (3 steady 3–5 s sweeps for suspect regions), or `Identify Pot` (end stops + midpoint for resistance/taper).
- For `Calibration`, remove the pot, connect a `4.7`, `10`, `22`, or `47 kΩ` resistor across pins `6`+`7` (joined) and pin `8`, and capture; saves to `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Pack notes

Passive potentiometer tester (PB2 pull-up + PC3 ADC) - live position dial, 3-pass sweep analysis, resistance/taper ID and reference resistor calibration.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/gbhobbytech/flipper-pot-tester)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← All Pack Apps](/apps/pack/)
