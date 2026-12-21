---
title: "NFC Apdu Spy"
description: "Emulates an ISO14443-4A badge and logs all APDUs from a phone."
pack: extra
category: "NFC"
appid: "nfc_apdu_spy"
lastUpdated: false
original: ["https://github.com/Menrix/NFC_Apdu_Spy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy"]
---
# NFC Apdu Spy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_spy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Emulates an ISO14443-4A badge and logs all APDUs from a phone.

![NFC Apdu Spy screenshot on Flipper Zero](/pack/screens/nfc_apdu_spy.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/nfc_apdu_spy.fap` |
| **Author** | Menrix (Don_Key_Moustache) |
| **Version** | `1.0.2` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Menrix/NFC_Apdu_Spy" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → NFC Apdu Spy`, choose a `.txt` profile in `/ext/apps_data/nfc_apdu_spy/profiles` (or `Scan` a real tag to create one), and start spying.
- Hold a phone or reader to the Flipper to emulate the ISO14443-4A / ISO-DEP tag and view live bidirectional APDUs and replies; save timestamped `.txt` logs to `/ext/apps_data/nfc_apdu_spy` on exit.
- Controls: `Left`/`Right` or long `OK` toggle 1-bit/Gray view, `Back` stops spying (prompts to save), and long `OK` in the tag list renames or deletes a profile.
- Edit profile `.txt` files with `# Name`, `UID`, `ATQA`, `SAK`, `ATS`, and `<APDU> <reply>` rules (use `*` as the wildcard default reply).

## Pack notes

Emulates an ISO14443-4A / ISO-DEP tag with editable profiles and logs all APDUs and replies live and to `apps_data/nfc_apdu_spy`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Menrix/NFC_Apdu_Spy)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy)
- [← All Pack Apps](/apps/pack/)
