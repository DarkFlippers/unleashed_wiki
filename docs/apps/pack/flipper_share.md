---
title: "Flipper Share"
description: "Direct file transfer between flippers via Sub-GHz."
pack: base
category: "Sub-GHz"
appid: "flipper_share"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share"]
---
# Flipper Share

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Direct file transfer between flippers via Sub-GHz.

![Flipper Share screenshot on Flipper Zero](/pack/screens/flipper_share.png)

| | |
|---|---|
| **Pack** | Base Pack |
| **Category** | Sub-GHz |
| **SD path** | `/ext/apps/Sub-GHz/flipper_share.fap` |
| **Author** | @lomalkin |
| **Version** | `1.5` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/flipper_share) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share" target="_blank" rel="noopener">upstream documentation</a>.</p>

- On the receiving Flipper, open `Apps → Sub-GHz → Flipper Share` and select `Receive`; on the sender, select `Send`, pick a file, and press `OK`.
- Transfers any file hardware-free over the internal CC1101 at ~700 B/s using a resumable, integrity-checked protocol; supports broadcast so multiple receivers can download at once.
- Wait until MD5 verification completes; received files are saved to `/ext/inbox/`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the **default** Unleashed build and the <span class="ul-build-tag ul-build-e">e</span> build. To install separately, download the Base pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/flipper_share)
- [← All Pack Apps](/apps/pack/)
