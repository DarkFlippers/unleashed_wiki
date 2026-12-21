---
title: "Passport Reader"
description: "Liest elektronische Reisepässe und eMRTD-Reisedokumente über NFC mittels BAC-Authentifizierung aus."
pack: extra
category: "NFC"
appid: "passy"
lastUpdated: false
original: ["https://github.com/bettse/passy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy"]
---
# Passport Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/passy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Liest elektronische Reisepässe und eMRTD-Reisedokumente über NFC mittels BAC-Authentifizierung aus.

![Passport Reader-Screenshot auf dem Flipper Zero](/pack/screens/passy.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/passy.fap` |
| **Autor** | bettse |
| **Version** | `1.6` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/passy) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/bettse/passy" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → Passport Reader` und gib die MRZ-BAC-Zugangsdaten des Reisepasses ein: Passnummer, Geburtsdatum und Ablaufdatum.
- Halte die Rückseite des Flipper Zero flach auf den ePassport-/eMRTD-NFC-Chip, um zu authentifizieren und die Daten auszulesen.
- Aktiviere den Flipper-`Debug`-Modus, um das versteckte `Advanced`-Menü zum Prüfen zusätzlicher Datengruppen (DGs) freizuschalten.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/bettse/passy)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/passy)
- [← Alle Pack-Apps](/de/apps/pack/)
