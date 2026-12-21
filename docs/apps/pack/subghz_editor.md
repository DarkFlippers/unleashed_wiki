---
title: "Sub-GHz Editor"
description: "Sub-GHz Editor: Edit frequency presets, custom frequencies, and key codes in saved Sub-GHz files."
pack: extra
category: "Sub-GHz"
appid: "subghz_editor"
lastUpdated: false
original: ["https://github.com/vazgen3201/flipper-subghz-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor"]
---
# Sub-GHz Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Sub-GHz Editor: Edit frequency presets, custom frequencies, and key codes in saved Sub-GHz files.

![Sub-GHz Editor screenshot on Flipper Zero](/pack/screens/subghz_editor.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Sub-GHz |
| **Subfolder** | `Files` |
| **SD path** | `/ext/apps/Sub-GHz/Files/subghz_editor.fap` |
| **Author** | Vazgen Grigoryan |
| **Version** | `1.1` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/subghz_editor) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/vazgen3201/flipper-subghz-editor" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Sub-GHz → Files → Sub-GHz Editor` and choose `Open .sub File` from `/ext/subghz` (or open a `.sub` directly via File Manager).
- Inspect `Proto:`, cycle standard frequency presets (`315`–`915 MHz`), or enter a custom Hz/MHz value validated for CC1101 bands (`300–348`, `387–464`, `779–928 MHz`).
- Edit the hexadecimal `Key:` payload on-device with live hex validation.
- Select `Save (Overwrite)` to update the file in place or `Save As Copy` to write a separate `_edit.sub` backup.

## Pack notes

Edit frequency preset, custom frequency and hex key code of saved .sub files, overwrite in place or save as a copy.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/vazgen3201/flipper-subghz-editor)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/subghz_editor)
- [← All Pack Apps](/apps/pack/)
