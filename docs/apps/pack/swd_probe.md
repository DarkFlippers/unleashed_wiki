---
title: "SWD Probe"
description: "ARM SWD (Single Wire Debug) Probe."
pack: base
category: "GPIO"
appid: "swd_probe"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-swd_probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe"]
---
# SWD Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/swd_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

ARM SWD (Single Wire Debug) Probe.

![SWD Probe screenshot on Flipper Zero](/pack/screens/swd_probe.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **Subfolder** | `Programmers` |
| **SD path** | `/ext/apps/GPIO/Programmers/swd_probe.fap` |
| **Author** | @g3gg0 & (fixes by @xMasterX) |
| **Version** | `1.4` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/swd_probe) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/g3gg0/flipper-swd_probe" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect Flipper `GND` to the target board and attach two test probes to any two Flipper GPIO header pins.
- Open `Apps → GPIO → Programmers → SWD Probe` and probe target pads until the Flipper beeps and displays the detected SWD pinout and chip ID register.
- For automation, place `.swd` scripts in `/sd/swd/` using commands such as `apscan`, `apselect`, `mem_dump`, `mem_write`, `swd_clock_delay`, and `block_size` (`4`–`4096`).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/g3gg0/flipper-swd_probe)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/swd_probe)
- [← All Pack Apps](/apps/pack/)
