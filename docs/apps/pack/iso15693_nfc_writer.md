---
title: "ISO 15693-3 NFC Writer"
description: "Read and write data blocks on ISO 15693-3 (NFC-V) high-frequency RFID/NFC tags."
pack: extra
category: "NFC"
appid: "iso15693_nfc_writer"
lastUpdated: false
original: ["https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer"]
---
# ISO 15693-3 NFC Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iso15693_nfc_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Read and write data blocks on ISO 15693-3 (NFC-V) high-frequency RFID/NFC tags.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Author** | ch4istO |
| **Official Catalog** | Not in official catalog |

## How to use

- Open `Apps → NFC → ISO 15693-3 NFC Writer` and hold an ISO 15693-3 (NFC-V) tag to the Flipper back.
- Use `Read Single Block`, `Read Dump`, `Write Single Block`, `Write Dump`, or `FF to All Block` (`.txt` files in `/ext/apps_data/ISO15693-3_Writer`).
- Configure `AFI`/`DSFID` or lock blocks via `Lock Block`, `Lock All Blocks`, and `Lock AFI` (locking is irreversible).

## How to get it

Preinstalled in the Unleashed e build. To add it to a default or c build, download the Extra pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← All Pack Apps](/apps/pack/)
