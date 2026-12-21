---
title: "IR RAW Edit"
description: "Open an infrared .ir signal, see its waveform, pick start/end with the arrows and save just the trimmed part as a RAW signal."
pack: extra
category: "Infrared"
appid: "ir_raw_edit"
lastUpdated: false
original: ["https://github.com/Lechnio/IR-RAW-Edit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit"]
---
# IR RAW Edit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_raw_edit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra Pack</span>
  <span class="ul-pack-cat-pill">Infrared</span>
</div>

Open an infrared .ir signal, see its waveform, pick start/end with the arrows and save just the trimmed part as a RAW signal.

![IR RAW Edit screenshot on Flipper Zero](/pack/screens/ir_raw_edit.png)

| | |
|---|---|
| **Pack** | Extra Pack |
| **Category** | Infrared |
| **SD path** | `/ext/apps/Infrared/ir_raw_edit.fap` |
| **Author** | Lechnio |
| **Version** | `1.0` |
| **Official Catalog** | [Published by Author](https://lab.flipper.net/apps/ir_raw_edit) |

## How to use

<p class="ul-pack-manual-src">Usage notes distilled from the <a href="https://github.com/Lechnio/IR-RAW-Edit" target="_blank" rel="noopener">upstream documentation</a>.</p>

- Open `Apps → Infrared → IR RAW Edit` and pick `Select .ir file` from `/ext/infrared` or `Merge .ir signals` (analysis/editing only — never transmits IR).
- Auto-locates the longest clean frame with `A`/`B` markers, switching from envelope view (edge density) to real square-wave view when zoomed past ~`40 ms`, with a top overview strip.
- Hold `OK` for the action menu to `Save` the A..B slice as a new `.ir`, `Decode` frames via firmware decoders, cut middle segments, or undo.
- Configure `Normalize jitter`, `Merge gap`, and `Repeat` in `Config`, or merge buttons from multiple `.ir` files into one playable RAW signal.

## Pack notes

Trim, cut, undo and merge saved .ir signals, normalize jitter, decode the selection and save it as raw or parsed.

## How to get it

<div class="ul-pack-install-box">

Preinstalled in the Unleashed <span class="ul-build-tag ul-build-e">e</span> build. To add it to a **default** or <span class="ul-build-tag ul-build-c">c</span> build, download the Extra pack from [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) and copy the app to your SD card.

</div>

## Links

- [Upstream repository](https://github.com/Lechnio/IR-RAW-Edit)
- [Pack source (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit)
- [Flipper Lab Catalog](https://lab.flipper.net/apps/ir_raw_edit)
- [← All Pack Apps](/apps/pack/)
