---
title: "Filter Scout"
description: "Emulates a key from a .nfc dump and shows which anti-clone filters the reader runs, then the tags that pass them. Vizit (Ultralight EV1) and Iron Logic (MIFARE Classic) readers. Test tag runs a Vizit or Iron Logic reader's filters on a tag."
pack: base
category: "NFC"
appid: "filter_scout"
lastUpdated: false
original: ["https://github.com/DarkFlippers/filter-scout", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout"]
---
# Filter Scout

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/filter_scout.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Emulates a key from a .nfc dump and shows which anti-clone filters the reader runs, then the tags that pass them. Vizit (Ultralight EV1) and Iron Logic (MIFARE Classic) readers. Test tag runs a Vizit or Iron Logic reader's filters on a tag.

![Filter Scout screenshot on Flipper Zero](/pack/screens/filter_scout.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | NFC |
| **Subfolder** | `Access` |
| **SD path** | `/ext/apps/NFC/Access/filter_scout.fap` |
| **Author** | mishamyte |
| **Version** | `1.7` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/DarkFlippers/filter-scout" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → Access → Filter Scout` and pick `Scan reader` (bundled key) or `Advanced scan` (your own `.nfc` dump from `/ext/nfc`; Ultralight auto-selects Vizit, MIFARE Classic selects Iron Logic).
- Hold the Flipper to a Vizit (MIFARE Ultralight EV1) or Iron Logic (MIFARE Classic) intercom reader to see which anti-clone checks run.
- Detects filters such as Vizit `Gen1 backdoor` (`40`), `GET_VERSION` (`60`) vendor-byte checks (`34` Mikron vs `04` NXP), and page 3 `OTP write test`; press `OK` for details or `Right` for compatible blanks.
- Use `Test tag` to pick Vizit or Iron Logic and run that reader's filters against a physical tag held to the Flipper back.

## Pack notes

Emulate a key from a .nfc dump and see which anti-clone filters a Vizit or Iron Logic reader runs on it, then which tags pass them. Test tag runs a Vizit or Iron Logic reader's filters on a tag.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/DarkFlippers/filter-scout)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← All Pack Apps](/apps/pack/)
