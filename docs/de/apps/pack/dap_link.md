---
title: "DAP Link"
description: "Ermöglicht die Nutzung des Flipper als Debug-Probe für ARM-Geräte und implementiert das CMSIS-DAP-Protokoll."
pack: base
category: "GPIO"
appid: "dap_link"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link"]
---
# DAP Link

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dap_link.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Ermöglicht die Nutzung des Flipper als Debug-Probe für ARM-Geräte und implementiert das CMSIS-DAP-Protokoll.

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/dap_link.fap` |
| **Version** | `1.4` |
| **Offizieller Katalog** | [Offiziell (OFW)](https://lab.flipper.net/apps/dap_link) |

## Verwendung

- Öffne `Apps → GPIO → Programmers → DAP Link` und lies `Help and Pinout`, um dein ARM-Zielgerät für SWD/JTAG und optional UART zu verdrahten.
- Konfiguriere `SWC SWD Pins`, `UART Pins` oder `Swap TX RX` passend zu deiner Verkabelung.
- Verbinde den Flipper per USB mit dem Computer, um ihn als CMSIS-DAP-v1/v2-Debug-Probe und USB-UART-Brücke zu nutzen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/dap_link)
- [← Alle Pack-Apps](/de/apps/pack/)
