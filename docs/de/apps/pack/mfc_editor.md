---
title: "MIFARE Classic Editor"
description: "Anwendung zum Anzeigen und Bearbeiten von MIFARE Classic .nfc-Dateien."
pack: base
category: "NFC"
appid: "mfc_editor"
lastUpdated: false
original: ["https://github.com/TollyH/flipper-apps/tree/main/mfc-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor"]
---
# MIFARE Classic Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfc_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Anwendung zum Anzeigen und Bearbeiten von MIFARE Classic .nfc-Dateien.

![MIFARE Classic Editor-Screenshot auf dem Flipper Zero](/pack/screens/mfc_editor.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | NFC |
| **Unterordner** | `MIFARE` |
| **SD-Pfad** | `/ext/apps/NFC/MIFARE/mfc_editor.fap` |
| **Autor** | TollyH |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/mfc_editor) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/TollyH/flipper-apps/tree/main/mfc-editor" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → MIFARE → MIFARE Classic Editor` und lade einen gespeicherten MIFARE-Classic-Mini- (0.3K), 1K- oder 4K-`.nfc`-Dump (4- oder 7-Byte-UID).
- Durchsuche Daten nach Sektor und Block, um Rohblöcke oder gezielte Felder (`UID`, `BCC`, `Manufacturer Bytes`, `Key A`, `Key B`, `Access Bits`, `User Byte`) zu bearbeiten.
- Nutze bei 4-Byte-UID-Karten die integrierte `BCC`-Prüfung zum Erkennen und Korrigieren ungültiger BCC-Bytes; existiert eine `.shd`-Shadow-Datei, wähle zwischen Bearbeitung der `.nfc`- oder `.shd`-Datei.
- Klammerwerte bei Zugriffsbits zeigen erwartete Prüfbits und korrigieren sich beim Bearbeiten automatisch; ungültige Prüfbits sperren auf echten Karten den gesamten Sektor, und ein lesbarer `Key B` kann nicht authentifizieren.

## Pack-Hinweise

Dumps direkt auf dem Flipper bearbeiten.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/TollyH/flipper-apps/tree/main/mfc-editor)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/mfc_editor)
- [← Alle Pack-Apps](/de/apps/pack/)
