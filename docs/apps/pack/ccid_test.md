---
title: "CCID Emu"
description: "Emulates a USB smart card reader (CCID) with an ISO7816 T=0 card."
pack: extra
category: "USB"
appid: "ccid_test"
lastUpdated: false
original: ["https://github.com/kidbomb/flipper-ccid-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app"]
---
# CCID Emu

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ccid_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emulates a USB smart card reader (CCID) with an ISO7816 T=0 card.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | USB |
| **SD path** | `/ext/apps/USB/ccid_test.fap` |
| **Author** | Filipe Rodrigues |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/ccid_test) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/kidbomb/flipper-ccid-app" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Connect the Flipper via USB-C and open `Apps → USB → CCID Emu`; it enumerates as a USB CCID smart card reader (`VID 0x076B`, `PID 0x3A21`) with a virtual ISO7816 `T=0` card (`ATR 3B 00`) inserted automatically.
- Interact with it from a host PC/SC client such as `pcsc_scan` or `opensc-tool` (Linux requires `pcscd` running; short APDUs up to 255 bytes).
- Select `Insert smartcard` or `Remove smartcard` to simulate card events, and press `Back` to exit and restore normal Flipper USB mode.
- Development/testing emulator only: it answers test APDUs and cannot read or clone physical smart cards, and the USB serial console is unavailable while running.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/kidbomb/flipper-ccid-app)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_ccid_app)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/ccid_test)
- [← All Pack Apps](/apps/pack/)
