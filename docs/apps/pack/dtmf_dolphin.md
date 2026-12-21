---
title: "DTMF Dolphin"
description: "DTMF (Dual-Tone Multi-Frequency) dialer, Bluebox, and Redbox."
pack: base
category: "Tools"
appid: "dtmf_dolphin"
lastUpdated: false
original: ["https://github.com/litui/dtmf_dolphin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin"]
---
# DTMF Dolphin

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dtmf_dolphin.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Tools</span>
</div>

DTMF (Dual-Tone Multi-Frequency) dialer, Bluebox, and Redbox.

![DTMF Dolphin screenshot on Flipper Zero](/pack/screens/dtmf_dolphin.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Tools |
| **SD path** | `/ext/apps/Tools/dtmf_dolphin.fap` |
| **Author** | @litui & @xMasterX |
| **Version** | `1.4` |
| **Official Catalog** | [Published by UFW](https://lab.flipper.net/apps/dtmf_dolphin) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/litui/dtmf_dolphin" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Tools → DTMF Dolphin` and choose `Dialer`, `Bluebox`, `Redbox (US)`/`(UK)`/`(CA)`, or `Misc`.
- Use the D-pad and `OK` to play tone sequences over the Flipper speaker or GPIO `A6` (pin 3).
- Hardware note: the `2600 Hz` tone outputs ~`33 Hz` sharp due to sample-rate limits, and the Flipper's PWM buzzer degrades sine purity so strict DTMF decoders may not recognize speaker audio.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/litui/dtmf_dolphin)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/dtmf_dolphin)
- [← All Pack Apps](/apps/pack/)
