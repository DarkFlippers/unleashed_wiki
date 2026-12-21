---
title: "Flipper Share NFC"
description: "Direct file transfer between flippers via NFC."
pack: base
category: "NFC"
appid: "flipper_share_nfc"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc"]
---
# Flipper Share NFC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_nfc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Direct file transfer between flippers via NFC.

![Flipper Share NFC screenshot on Flipper Zero](/pack/screens/flipper_share_nfc.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/flipper_share_nfc.fap` |
| **Author** | @lomalkin |
| **Version** | `1.5` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/flipper_share_nfc) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc" target="_blank" rel="noopener">upstream documentation</a>.</p>

- On the receiving Flipper, open `Apps → NFC → Flipper Share NFC` and select `Receive via NFC`; on the sender, select `Send via NFC`, pick a file, and press `OK`.
- Hold both Flippers' NFC antennas (top/back edge) in contact; runs at ~7 KB/s over ISO14443-3A (the fastest Flipper Share transport).
- Interrupted transfers resume automatically when the antennas touch again; MD5-verified files save to `/ext/inbox/`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipper_share_nfc)
- [← All Pack Apps](/apps/pack/)
