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

![ISO 15693-3 NFC Writer screenshot on Flipper Zero](/pack/screens/iso15693_nfc_writer.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Author** | ch4istO |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → ISO 15693-3 NFC Writer` and hold an ISO 15693-3 / NFC-V tag (e.g., `ICODE SLIX`) against the Flipper back.
- Set `Set Address` and `Set Data` (4-byte default) before `Read/Write Single Block`, or use `Read Dump`, `Write Dump`, and `FF to All Block` (`.txt` dumps in `/ext/apps_data/ISO15693-3_Writer/`).
- Configure hex values via `Set AFI` / `Set DSFID` to write system identifiers, or use `Lock Block`, `Lock All Blocks`, `Lock AFI`, and `Lock DSFID` (all lock operations are permanent and irreversible).

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← All Pack Apps](/apps/pack/)
