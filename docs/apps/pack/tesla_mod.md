---
title: "Tesla Mod"
description: "Tesla CAN bus toolkit — FSD region-gate bypass, nag killer, BMS dashboard, and more. Requires CAN Add-On."
pack: extra
category: "GPIO"
appid: "tesla_mod"
lastUpdated: false
original: ["https://github.com/hypery11/flipper-tesla-fsd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod"]
---
# Tesla Mod

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tesla_mod.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Tesla CAN bus toolkit — FSD region-gate bypass, nag killer, BMS dashboard, and more. Requires CAN Add-On.

![Tesla Mod screenshot on Flipper Zero](/pack/screens/tesla_mod.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | GPIO |
| **SD path** | `/ext/apps/GPIO/tesla_mod.fap` |
| **Author** | hypery11 |
| **Version** | `2.16.1` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/hypery11/flipper-tesla-fsd" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Attach a CAN Add-On board to Flipper GPIO (`A4`, `A6`, `A7`, `B3`) and connect to the Tesla vehicle CAN bus (Model 3/Y/S/X).
- Open `Apps → GPIO → Tesla Mod` and select `HW3`, `HW4 (FSD V14)`, or Legacy (`HW1`/`HW2`), or let `0x398` auto-detect hardware.
- Use the live BMS dashboard, diagnostics, nag killer, vehicle toggles (`Hazard Lights`, `Auto Wipers Off`), or `TLSSC Restore` (`0x331`).
- Note: FSD features require an active Tesla FSD entitlement (non-FSD tools do not), and CAN mods carry VIN-level ban risks; captures save to `/ext/apps_data/tesla_mod/captures`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/hypery11/flipper-tesla-fsd)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_tesla_mod)
- [← All Pack Apps](/apps/pack/)
