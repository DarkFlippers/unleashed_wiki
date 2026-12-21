---
title: "QR Code"
description: "Erzeugt und zeigt QR-Codes aus gespeicherten Textdateien auf der SD-Karte auf dem Display des Flipper Zero an."
pack: extra
category: "Tools"
appid: "qrcode"
lastUpdated: false
original: ["https://github.com/bmatcuk/flipperzero-qrcode", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode"]
---
# QR Code

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/qrcode.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge</span>
</div>

Erzeugt und zeigt QR-Codes aus gespeicherten Textdateien auf der SD-Karte auf dem Display des Flipper Zero an.

![QR Code-Screenshot auf dem Flipper Zero](/pack/screens/qrcode.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Werkzeuge |
| **SD-Pfad** | `/ext/apps/Tools/qrcode.fap` |
| **Autor** | Bob Matcuk |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/qrcode) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/bmatcuk/flipperzero-qrcode" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Erstelle `.qrcode`-Textdateien in `/ext/qrcodes` mit `Filetype: QRCode`, `Version: 0` (schneller) und `Message: <text>`.
- Nutze für mehrzeiligen Text oder manuelle Kodierung `Version: 1` mit mehreren `Message:`-Zeilen sowie optional `QRMode` (`N` numerisch usw.), `QRVersion` und `QRECC` in dieser Reihenfolge (bei Weglassen automatisch gewählt).
- Öffne `Apps → Tools → QR Code` und wähle eine `.qrcode`-Datei zur Anzeige auf dem Display.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/bmatcuk/flipperzero-qrcode)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/qrcode)
- [← Alle Pack-Apps](/de/apps/pack/)
