---
title: "Servo Tester 2"
description: "App uses A7 pin for servo PWM output."
pack: extra
category: "GPIO"
appid: "servotester2"
lastUpdated: false
original: ["https://github.com/mhasbini/ServoTesterApp/tree/master", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp"]
---
# Servo Tester 2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

App uses A7 pin for servo PWM output.

![Servo Tester 2 screenshot on Flipper Zero](/pack/screens/servotester2.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **Subfolder** | `Testers` |
| **SD path** | `/ext/apps/GPIO/Testers/servotester2.fap` |
| **Author** | @mhasbini |
| **Version** | `1.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/mhasbini/ServoTesterApp/tree/master" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Wire the servo PWM signal pin to Flipper `A7` and connect servo power with a common `GND` to the Flipper.
- Open `Apps → GPIO → Testers → Servo Tester 2` and press `Up`/`Down` to switch between `Manual`, `Center`, and `Sweep` modes.
- In `Manual` mode (0°–180°), press `Left` to increase angle by 10° and `Right` to decrease by 10°.
- `Center` moves the servo to 90°; `Sweep` alternates between 0° and 180° every 1 second.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/mhasbini/ServoTesterApp/tree/master)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp)
- [← All Pack Apps](/apps/pack/)
