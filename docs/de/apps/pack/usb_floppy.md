---
title: "USB Floppy"
description: "Emuliert ein USB-Diskettenlaufwerk (UFI) aus einem 720K- oder 1,44M-Diskettenabbild."
pack: extra
category: "USB"
appid: "usb_floppy"
lastUpdated: false
original: ["https://github.com/piersroberts/flipperfloppy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy"]
---
# USB Floppy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_floppy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emuliert ein USB-Diskettenlaufwerk (UFI) aus einem 720K- oder 1,44M-Diskettenabbild.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | USB |
| **SD-Pfad** | `/ext/apps/USB/usb_floppy.fap` |
| **Autor** | piersroberts |
| **Version** | `0.1.3` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/piersroberts/flipperfloppy" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Lege exakt große `.img`-Diskettenabbilder (`1,474,560` Bytes für 1,44M oder `737,280` Bytes für 720K) auf der SD-Karte ab.
- Öffne `Apps → USB → USB Floppy`, stelle `Transport` (`CBI` zuerst, oder `Bulk-Only`, falls das BIOS das Laufwerk nicht erkennt) und `Write protect` (schreibgeschützt) ein und wähle dann `Select disk image`.
- Lade zum Booten älterer PCs zuerst das Image, stecke direkt in einen rückseitigen USB-Port (keine Hubs), aktiviere USB-Legacy-Unterstützung und boote von `USB-FDD` oder `USB Floppy`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/piersroberts/flipperfloppy)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_floppy)
- [← Alle Pack-Apps](/de/apps/pack/)
