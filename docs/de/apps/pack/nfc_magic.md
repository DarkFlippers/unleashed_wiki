---
title: "NFC Magic"
description: "Anwendung zum Beschreiben von NFC-Tags mit änderbarem Sektor 0."
pack: base
category: "NFC"
appid: "nfc_magic"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic"]
---
# NFC Magic

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_magic.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Anwendung zum Beschreiben von NFC-Tags mit änderbarem Sektor 0.

![NFC Magic-Screenshot auf dem Flipper Zero](/pack/screens/nfc_magic.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | NFC |
| **Unterordner** | `MIFARE` |
| **SD-Pfad** | `/ext/apps/NFC/MIFARE/nfc_magic.fap` |
| **Version** | `2.4` |
| **Offizieller Katalog** | [Offiziell (OFW)](https://lab.flipper.net/apps/nfc_magic) |

## Verwendung

- Öffne `Apps → NFC → MIFARE → NFC Magic` und halte einen Magic-Tag (beschreibbarer Sektor 0) zum Erkennen an den Flipper.
- Nutze `Write` (mit einer `.nfc`-Datei), `Write UID`, `Dump` oder `Wipe`, um den Tag zu beschreiben oder zu löschen.
- Führe bei Bedarf chipspezifische Optionen wie `Auth With Password`, `Change password`, `Set Shadow Mode` und Direct-Write-Mode-Umschalter aus.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/nfc_magic)
- [← Alle Pack-Apps](/de/apps/pack/)
