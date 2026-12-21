---
title: "DCF77 Clock Spoof"
description: "Spoof a DCF77 time signal with a selectable time on the RFID antenna and the GPIO A4 pin."
pack: extra
category: "Tools"
appid: "dcf77_clock_spoof"
lastUpdated: false
original: ["https://github.com/molodos/dcf77-clock-spoof", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof"]
---
# DCF77 Clock Spoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77_clock_spoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Tools / Clocks</span>
</div>

Spoof a DCF77 time signal with a selectable time on the RFID antenna and the GPIO A4 pin.

![DCF77 Clock Spoof screenshot on Flipper Zero](/pack/screens/dcf77_clock_spoof.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Tools |
| **Subfolder** | `Clocks` |
| **SD path** | `/ext/apps/Tools/Clocks/dcf77_clock_spoof.fap` |
| **Author** | mdaskalov & Molodos |
| **Version** | `1.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/dcf77_clock_spoof) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/molodos/dcf77-clock-spoof" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → Clocks → DCF77 Clock Spoof`; place a DCF77 clock within `50 cm` of the RFID antenna (syncs in 2–5 min), or use `77.5 kHz` PWM on GPIO `A4` (pin 4).
- Default controls: `OK` toggles LED blinking, `Up`/`Down` switches between `CEST` (DST) and `CET`, and `Left`/`Right` enters edit mode.
- Edit mode controls: `Left`/`Right` selects hours/minutes/seconds, `Up`/`Down` adjusts value (rolls date on overflow), `OK` saves, and `Back` discards.
- For GPIO `A4` output, connect a ferrite antenna via a `330 Ω` resistor and capacitor to `GND` (or a small beeper/earbud); keep range short for local testing.

## Pack notes

fork of dcf77-clock-sync.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/molodos/dcf77-clock-spoof)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/dcf77_clock_spoof)
- [← All Pack Apps](/apps/pack/)
