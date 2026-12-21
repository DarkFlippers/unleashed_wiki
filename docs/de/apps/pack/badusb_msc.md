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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/ZombieDolphin/BadUSB_MSC" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Lege DuckyScript-`.txt`-Payloads in `/ext/badusb` ab und öffne `Apps → USB → BadUSB MSC`, um eine HID-Tastatur zusammen mit einem persistenten virtuellen 8-MiB-FAT16-Laufwerk (`drive.img`, unter Windows als `BADUSBMSC` bezeichnet) bereitzustellen.
- Wähle unter `BadUSB` ein Skript und konfiguriere Tastaturlayout (55 `.kl`-Layouts werden automatisch ohne Überschreiben eigener Layouts installiert), USB-Identität oder USB/BLE-HID-Transport (MSC-Laufwerk nur über USB).
- Verwalte unter `Files` lokale Dateien auf dem isolierten FAT16-Volume; App-Daten liegen in `/ext/apps_data/badusb_msc`.
- Wirf `BADUSBMSC` am Host sicher aus, bevor du die App schließt oder USB abziehst, um Beschädigungen des virtuellen Laufwerks zu vermeiden.

## Pack-Hinweise

Kombiniertes USB-HID-BadUSB + isoliertes FAT16-USB-Massenspeicherlaufwerk mit integriertem Dateimanager. Fixes für RAM/OOM, USB-HID/MSC-Stabilität, FAT16-Remount, `assets/layouts` & konfigurierbaren Laufwerksnamen von @xMasterX.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/ZombieDolphin/BadUSB_MSC)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/badusb_msc)
- [← Alle Pack-Apps](/de/apps/pack/)
