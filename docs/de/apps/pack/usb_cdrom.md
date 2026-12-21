---
title: "USB CD-ROM"
description: "Emuliert ein USB-CD/DVD-ROM-Laufwerk aus .iso-Abbildern auf der SD-Karte."
pack: extra
category: "USB"
appid: "usb_cdrom"
lastUpdated: false
original: ["https://github.com/piersroberts/flippercd", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom"]
---
# USB CD-ROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_cdrom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emuliert ein USB-CD/DVD-ROM-Laufwerk aus .iso-Abbildern auf der SD-Karte.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | USB |
| **SD-Pfad** | `/ext/apps/USB/usb_cdrom.fap` |
| **Autor** | piersroberts |
| **Version** | `0.1.2` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/piersroberts/flippercd" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Lege einfache `.iso`-Abbilder mit 2048-Byte-Sektoren unter 4 GB auf der SD-Karte ab (`.bin`/`.cue`, `.nrg`, `.mdf` und Audio-CDs werden nicht unterstützt).
- Öffne `Apps → USB → USB CD-ROM`, überschreibe optional `Disc type` (Images >912 MB nutzen standardmäßig DVD-ROM), wähle `Insert disc` und verbinde per USB.
- Drücke `OK` zum Auswerfen (oder halte `OK` zum erzwungenen Auswerfen bei BIOS/DOS-Sperre `Locked`), drücke erneut `OK` zum Live-Wechseln von `.iso`-Dateien und `Back` zum Trennen.
- Wähle zum Booten eines PCs zuerst die `.iso`, stecke direkt in einen rückseitigen USB-Port (keine Hubs) und wähle `USB CDROM` oder `USB CD/DVD` im Bootmenü.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/piersroberts/flippercd)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/usb_cdrom)
- [← Alle Pack-Apps](/de/apps/pack/)
