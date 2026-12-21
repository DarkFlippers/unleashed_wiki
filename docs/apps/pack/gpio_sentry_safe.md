---
title: "[GPIO] Sentry Safe"
description: "App exploiting vulnerability to open any Sentry Safe and Master Lock electronic safe without any pin code via UART pins."
pack: base
category: "GPIO"
appid: "gpio_sentry_safe"
lastUpdated: false
original: ["https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe"]
---
# [GPIO] Sentry Safe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_sentry_safe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

App exploiting vulnerability to open any Sentry Safe and Master Lock electronic safe without any pin code via UART pins.

![[GPIO] Sentry Safe screenshot on Flipper Zero](/pack/screens/gpio_sentry_safe.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/gpio_sentry_safe.fap` |
| **Author** | @H4ckd4ddy & @xMasterX (ported to latest firmware) |
| **Version** | `2.0` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/gpio_sentry_safe) |

## How to use

- Open `Apps → GPIO → [GPIO] Sentry Safe` and long-press `OK` to open the wiring guide (scroll with `Up`/`Down`).
- Connect the safe's UART lines to Flipper GPIO as shown in the in-app help menu.
- Choose a 5-digit code (or `00000` to clear), select `P` (Primary) or `S` (Secondary), and press `OK` to send the unlock payload.

## Detailed guide

- [Read the full wiki guide for this app](/apps/sentry-safe)

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/gpio_sentry_safe)
- [← All Pack Apps](/apps/pack/)
