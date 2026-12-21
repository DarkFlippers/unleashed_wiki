---
title: "BarCode ScannerE"
description: "Emuliert einen Barcode-Scanner zum Testen von Registrierkassen. Warum einen Scanner kaufen, wenn du einen Flipper hast?"
pack: extra
category: "USB"
appid: "bc_scanner"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_bc_scanner_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator"]
---
# BarCode ScannerE

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bc_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Emuliert einen Barcode-Scanner zum Testen von Registrierkassen. Warum einen Scanner kaufen, wenn du einen Flipper hast?

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | USB |
| **SD-Pfad** | `/ext/apps/USB/bc_scanner.fap` |
| **Autor** | Igor Danilov |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/bc_scanner) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/polarikus/flipper-zero_bc_scanner_emulator" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde den Flipper über USB (emuliert einen `19200`-Baud-COM-Port) oder `UART (TX 13 / RX 14)` und öffne `Apps → USB → BarCode ScannerE`.
- Speichere für den Dateimodus Klartext-Barcodes (inkl. GS1/GS-Steuerzeichen) mit der Endung `.bc` in `/ext/bcscanner`.
- Wähle eine `.bc`-Datei und drücke `Run`, um zu senden, bis das Display `100%` erreicht; drücke erneut `Run` zum Wiederholen oder `Back` zum Beenden.
- Unterstützt zudem eine Android-Begleit-App (`flipper-zero_bc_scanner_emulator-Android-app`), die Barcodes/QR-Codes per Smartphone-Kamera scannt und ohne `.bc`-Dateien über BLE-RPC weiterleitet.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/polarikus/flipper-zero_bc_scanner_emulator)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/bc_scanner)
- [← Alle Pack-Apps](/de/apps/pack/)
