---
title: "AmiTool"
description: "An NTAG215 toolkit for Flipper Zero to work with tags used with gaming consoles."
pack: extra
category: "NFC"
appid: "ami_tool"
lastUpdated: false
original: ["https://github.com/Firefox2100/ami-tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool"]
---
# AmiTool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ami_tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">NFC / Gaming</span>
</div>

An NTAG215 toolkit for Flipper Zero to work with tags used with gaming consoles.

![AmiTool screenshot on Flipper Zero](/pack/screens/ami_tool.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | NFC |
| **Subfolder** | `Gaming` |
| **SD path** | `/ext/apps/NFC/Gaming/ami_tool.fap` |
| **Author** | Firefox2100 |
| **Version** | `0.3.0` |
| **Official Catalog** | Not in official catalog |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Firefox2100/ami-tool" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → NFC → Gaming → AmiTool` and choose `Read`, `Generate` (`Select by Name` or `Select by Games`), or `Blank Tag Emulation`.
- Place your own `key_retail.bin` in `/ext/apps_data/ami_tool` to enable character generation and `Change UID` randomization (not bundled).
- From a loaded tag, choose `Emulate`, `Write to Tag` (blank `NTAG215`), `Change UID`, `Usage Info`, or `Save to Storage` as `.nfc`; generated tags start blank with no owner/game data.
- Hold the Flipper back against the console reader or physical tag while emulating or writing, and back up important tags first.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Firefox2100/ami-tool)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ami_tool)
- [← All Pack Apps](/apps/pack/)
