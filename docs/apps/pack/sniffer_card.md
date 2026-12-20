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

- Open `Apps → NFC → Sniffer Card`, pick `Set Sniffer UID`, and copy a target 4- or 7-byte UID (from tag, `.nfc` dump, or manual input) onto a matching Super Sniffer card.
- Tap the sniffer card on the target reader at least twice per sector to capture MIFARE Classic authentication traces.
- Select `Read Sniffer Card` to write nonces to `/ext/nfc/.mfkey32.log` for key recovery with the MFKey app.

## Pack notes

Read the MIFARE Classic authentications a Super Sniffer card captured from a reader and hand them to MFKey as nonces, and set the card's UID.

## How to get it

Preinstalled in the default Unleashed build and the e build. To install separately, download the Base pack from xMasterX/all-the-plugins releases and copy the app to your SD card.

## Links

- [Upstream repository](https://github.com/DarkFlippers/super-sniffer-card)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← All Pack Apps](/apps/pack/)
