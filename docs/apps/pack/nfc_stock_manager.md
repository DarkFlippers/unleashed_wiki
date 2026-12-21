---
title: "NFC Stock Manager"
description: "Manage inventory items via NFC tags."
pack: extra
category: "NFC"
appid: "nfc_stock_manager"
lastUpdated: false
original: ["https://github.com/Endika/flipper-nfc-stock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock"]
---
# NFC Stock Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_stock_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Manage inventory items via NFC tags.

![NFC Stock Manager screenshot on Flipper Zero](/pack/screens/nfc_stock_manager.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **SD path** | `/ext/apps/NFC/nfc_stock_manager.fap` |
| **Author** | Endika |
| **Version** | `0.1.7` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/nfc_stock_manager) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Endika/flipper-nfc-stock" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → NFC Stock Manager` and select `Scan tag` to open an existing item by UID (editing stock, minimum stock, and location) or create a new item.
- Browse `Inventory` to list, `Edit`, or `Delete` items, or use `Reset stock to 0` / `Clear all inventory` when starting fresh.
- Under `Settings → Select warehouse`, run `New database`, `Switch existing`, or `Rename current` for `.bin` files in `/ext/apps_data/nfc_stock_manager` (`default.bin`, `active_db.txt`).
- Run `Settings → Export CSV` to export the active warehouse database to `.csv`.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Endika/flipper-nfc-stock)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_stock)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/nfc_stock_manager)
- [← All Pack Apps](/apps/pack/)
