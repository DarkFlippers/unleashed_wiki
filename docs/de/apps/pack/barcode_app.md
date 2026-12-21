---
title: "Barcode App"
description: "Ermöglicht die Anzeige verschiedener Barcodes auf dem Display des Flipper Zero."
pack: base
category: "Tools"
appid: "barcode_app"
lastUpdated: false
original: ["https://github.com/Kingal1337/flipper-barcode-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen"]
---
# Barcode App

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/barcode_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge</span>
</div>

Ermöglicht die Anzeige verschiedener Barcodes auf dem Display des Flipper Zero.

![Barcode App-Screenshot auf dem Flipper Zero](/pack/screens/barcode_app.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Werkzeuge |
| **SD-Pfad** | `/ext/apps/Tools/barcode_app.fap` |
| **Autor** | @Kingal1337, AzureSky |
| **Version** | `2.1` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/barcode_app) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Kingal1337/flipper-barcode-generator" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → Barcode App` und wähle `Create Barcode` (`Left`/`Right` wählt das Format), `Load Barcode` oder `Edit Barcode` (zum Löschen bis ans Ende des Bearbeitungsformulars scrollen).
- Unterstützt `UPC-A` (11/12 Ziffern), `EAN-8` (7/8), `EAN-13` (12/13), `Code 39`, `Codabar`, `Code 128` (Set B), `Code 128C` und Version-1-`QR Code` (bis zu 41 Ziffern, 25 alphanumerische oder 17 ASCII-Zeichen).
- Die Eingabetastaturen beschränken sich auf gültige Formatzeichen; UPC/EAN berechnen Prüfziffern bei kürzerer Länge automatisch, Code 128C ergänzt ungerade Längen und Leerzeichen/Bindestriche werden ignoriert.
- Gespeicherte `.txt`-Einträge liegen in `/ext/apps_data/barcodes`; schau bei Validierungsfehlern in `Error Codes Info`.

## Ausführliche Anleitung

- [Vollständige Wiki-Anleitung für diese App lesen](/de/apps/barcode)

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Kingal1337/flipper-barcode-generator)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/barcode_app)
- [← Alle Pack-Apps](/de/apps/pack/)
