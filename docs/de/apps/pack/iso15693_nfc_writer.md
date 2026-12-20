---
title: "ISO 15693-3 NFC Writer"
description: "Liest und schreibt Datenblöcke auf ISO-15693-3-(NFC-V)-Hochfrequenz-RFID/NFC-Tags."
pack: extra
category: "NFC"
appid: "iso15693_nfc_writer"
lastUpdated: false
original: ["https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer"]
---
# ISO 15693-3 NFC Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/iso15693_nfc_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Liest und schreibt Datenblöcke auf ISO-15693-3-(NFC-V)-Hochfrequenz-RFID/NFC-Tags.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Autor** | ch4istO |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Öffne `Apps → NFC → ISO 15693-3 NFC Writer` und halte einen ISO-15693-3-Tag (NFC-V) an die Rückseite des Flippers.
- Nutze `Read Single Block`, `Read Dump`, `Write Single Block`, `Write Dump` oder `FF to All Block` (`.txt`-Dateien in `/ext/apps_data/ISO15693-3_Writer`).
- Konfiguriere `AFI`/`DSFID` oder sperre Blöcke über `Lock Block`, `Lock All Blocks` und `Lock AFI` (Sperren ist unumkehrbar).

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Alle Pack-Apps](/de/apps/pack/)
