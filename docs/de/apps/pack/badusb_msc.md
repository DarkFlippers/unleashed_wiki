---
title: "BadUSB MSC"
description: "BadUSB-Skripte und isolierter USB-Massenspeicher."
pack: extra
category: "USB"
appid: "badusb_msc"
lastUpdated: false
original: ["https://github.com/ZombieDolphin/BadUSB_MSC", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc"]
---
# BadUSB MSC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/badusb_msc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

BadUSB-Skripte und isolierter USB-Massenspeicher.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | USB |
| **SD-Pfad** | `/ext/apps/USB/badusb_msc.fap` |
| **Autor** | ZombieDolphin |
| **Version** | `0.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Lege Ducky-`.txt`-Skripte in `/ext/badusb` ab und öffne `Apps → USB → BadUSB MSC`, um BadUSB parallel zu einem isolierten FAT16-USB-Massenspeicher auszuführen.
- Stelle `Connection`, `Keyboard Layout (global)` (`.kl`), `Storage Name`, USB-Deskriptoren (`Set Manufacturer/Product Name`) oder BLE-Optionen in den Einstellungen ein.
- Verwalte Dateien auf dem isolierten FAT16-Laufwerk im integrierten Dateimanager; App-Daten liegen in `/ext/apps_data/badusb_msc`.

## Pack-Hinweise

Kombiniertes USB-HID-BadUSB + isoliertes FAT16-USB-Massenspeicherlaufwerk mit integriertem Dateimanager. Fixes für RAM/OOM, USB-HID/MSC-Stabilität, FAT16-Remount, `assets/layouts` & konfigurierbaren Laufwerksnamen von @xMasterX.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Alle Pack-Apps](/de/apps/pack/)
