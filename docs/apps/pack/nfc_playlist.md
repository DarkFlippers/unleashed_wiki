---
title: "NFC Playlist"
description: "A Tool used to running through a list of NFC cards."
pack: extra
category: "NFC"
appid: "nfc_playlist"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist"]
---
# NFC Playlist

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_playlist.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

A Tool used to running through a list of NFC cards.

![NFC Playlist screenshot on Flipper Zero](/pack/screens/nfc_playlist.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/nfc_playlist.fap` |
| **Author** | @acegoal07 |
| **Version** | `3.4` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → NFC Playlist` and use `Create Playlist`, `Edit playlist`, `Rename`, or `Delete` (`Add`/`Remove`/`Move` items) to manage lists.
- Playlist `.txt` files list one `.nfc` path per line (e.g. `/ext/nfc/link.nfc`) in `/ext/apps_data/nfc_playlist/playlists` (or another SD folder).
- Pick `Select playlist` to cycle through and emulate each `.nfc` card automatically.
- Configure `Emulate time`, `Delay time`, `LED indicator`, `Skip errors`, `Loop`, `Time controls`, and `User controls` (manual skip/rewind) in `Settings`, then run `Save settings`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/acegoal07/FlipperZero_NFC_Playlist/tree/main)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_playlist)
- [← All Pack Apps](/apps/pack/)
