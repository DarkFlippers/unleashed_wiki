---
title: "FDX-B Maker"
description: "FDX-B format file maker for animal microchips."
pack: extra
category: "RFID"
appid: "fdxb_maker"
lastUpdated: false
original: ["https://github.com/snowsign/fdxb-maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker"]
---
# FDX-B Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fdxb_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

FDX-B format file maker for animal microchips.

![FDX-B Maker screenshot on Flipper Zero](/pack/screens/fdxb_maker.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | RFID |
| **SD path** | `/ext/apps/RFID/fdxb_maker.fap` |
| **Author** | Skye Gibbs |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/fdxb_maker) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/snowsign/fdxb-maker" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → RFID → FDX-B Maker` and choose `New` or `Edit` to create or update ISO-compliant FDX-B `.rfid` files in `/ext/lfrfid` (ready to write to `T5577` or `EM4305` chips).
- Set `Country Code` (`0`–`999` ISO 3166; `900`–`998` manufacturer, `999` test; `1000`–`1023` non-standard) and 12-digit `National Identification Code` (`0`–`274877906943`).
- Configure `Animal bit`, `Retagging` (`0`–`7`), `User info` (`0`–`31`), `Visual start digit` (`0`–`7`), and `RUDI bit` (keep `No` for standard FDX-B).
- Use the 3-byte `Data block` for custom bytes, `Off`, or `Temp` mode to encode temperatures from `74°F` to `125°F`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/snowsign/fdxb-maker)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/fdxb_maker)
- [← All Pack Apps](/apps/pack/)
