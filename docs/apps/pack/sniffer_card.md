---
title: "Sniffer Card"
description: "Reads the Mifare Classic authentication traces a Super Sniffer card collected from a reader, and writes them out as MFKey32 nonces for the MFKey app to recover the keys from."
pack: base
category: "NFC"
appid: "sniffer_card"
lastUpdated: false
original: ["https://github.com/DarkFlippers/super-sniffer-card", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card"]
---
# Sniffer Card

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sniffer_card.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Reads the Mifare Classic authentication traces a Super Sniffer card collected from a reader, and writes them out as MFKey32 nonces for the MFKey app to recover the keys from.

![Sniffer Card screenshot on Flipper Zero](/pack/screens/sniffer_card.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/sniffer_card.fap` |
| **Author** | mishamyte |
| **Version** | `0.2` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/DarkFlippers/super-sniffer-card" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → Sniffer Card` and pick `Set Sniffer UID` to load a target UID from a tag, saved `.nfc` dump, or manual entry.
- Hold a matching 4-byte or 7-byte Super Sniffer card to the Flipper to write and verify the UID (each card only accepts its physical UID length).
- Tap the sniffer card on the target MIFARE Classic reader at least twice per sector to capture authentication nonces.
- Run `Read Sniffer Card` to inspect captured sectors, key types, and nonces, and save them to `/ext/nfc/.mfkey32.log` for MFKey.

## Pack notes

Read the MIFARE Classic authentications a Super Sniffer card captured from a reader and hand them to MFKey as nonces, and set the card's UID.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/DarkFlippers/super-sniffer-card)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← All Pack Apps](/apps/pack/)
