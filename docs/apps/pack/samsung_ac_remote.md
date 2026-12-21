---
title: "Samsung (Full)"
description: "IR remote for Samsung-protocol air conditioners."
pack: extra
category: "Infrared"
appid: "samsung_ac_remote"
lastUpdated: false
original: ["https://github.com/dappermint/samsung-ac-remote-flipper-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote"]
---
# Samsung (Full)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/samsung_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared / ACs</span>
</div>

IR remote for Samsung-protocol air conditioners.

![Samsung (Full) screenshot on Flipper Zero](/pack/screens/samsung_ac_remote.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **Subfolder** | `ACs` |
| **SD path** | `/ext/apps/Infrared/ACs/samsung_ac_remote.fap` |
| **Author** | xMasterX |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/samsung_ac_remote) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/dappermint/samsung-ac-remote-flipper-app" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Infrared → ACs → Samsung (Full)` and aim the Flipper IR LED at a Samsung AC unit.
- Use the D-pad and `OK` to control `Power` (on/off), `Mode` (`cool`/`heat`/`dry`/`fan`/`auto`), `Temp +/-` (`16`–`30 °C`, locked in fan mode), `Fan` (`auto`/`low`/`med`/`high`), and vertical `Swing`.
- Every press sends the full stateful Samsung A/C frame; state saves automatically to `/ext/apps_data/samsung_ac_remote/state.txt`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/dappermint/samsung-ac-remote-flipper-app)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/samsung_ac_remote)
- [← All Pack Apps](/apps/pack/)
