---
title: "HID File Transfer"
description: "Get client app in original repo."
pack: extra
category: "USB"
appid: "hidtransfer"
lastUpdated: false
original: ["https://github.com/Kavakuo/HID-File-Transfer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer"]
---
# HID File Transfer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hidtransfer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Get client app in original repo.

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | USB |
| **SD path** | `/ext/apps/USB/hidtransfer.fap` |
| **Author** | Kavakuo |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Kavakuo/HID-File-Transfer" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Transfers files over USB HID (~260 KB/s via 6 endpoints) without USB mass storage access; requires Windows (PowerShell, low-priv OK) or Linux (root required).
- Stage 1: Open a text editor on the host, run the BadUSB `HIDMinimalClient` payload (~3 min), save and execute the resulting PowerShell/Bash script, then extract and run the created `.zip`.
- Stage 2: Open `Apps → USB → HID File Transfer`, pick `Send Client` to push `HIDFullClient.zip`/`HIDFullClient.exe.zip` (~60 KB/s), then run `HIDFullClient` on the PC.
- Use `Send File` or `Receive File` (or `Debug Send`/`Debug Receive`) to exchange files with the host.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Kavakuo/HID-File-Transfer)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hid_file_transfer)
- [← All Pack Apps](/apps/pack/)
