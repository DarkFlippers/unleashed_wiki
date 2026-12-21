---
title: "ServoTester"
description: "Application uses A7 pin for servo PWM output. Has different modes: Manual, Center, Auto."
pack: extra
category: "GPIO"
appid: "servotester"
lastUpdated: false
original: ["https://github.com/spin7ion/flipper-servotester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester"]
---
# ServoTester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Application uses A7 pin for servo PWM output. Has different modes: Manual, Center, Auto.

![ServoTester screenshot on Flipper Zero](/pack/screens/servotester.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/servotester.fap` |
| **Author** | Alexander Semion |
| **Version** | `1.2` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/servotester) |

## How to use

- Connect the servo PWM signal wire to Flipper pin `A7` (and 5V on pin 1 / GND if powering a low-draw servo from Flipper).
- Open `Apps → GPIO → Testers → ServoTester` and cycle through `Manual`, `Center`, and `Auto` modes to test the servo.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/spin7ion/flipper-servotester)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/servotester)
- [← All Pack Apps](/apps/pack/)
