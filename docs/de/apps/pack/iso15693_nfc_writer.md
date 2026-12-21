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

![ISO 15693-3 NFC Writer-Screenshot auf dem Flipper Zero](/pack/screens/iso15693_nfc_writer.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **SD-Pfad** | `/ext/apps/NFC/iso15693_nfc_writer.fap` |
| **Autor** | ch4istO |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → ISO 15693-3 NFC Writer` und halte einen ISO-15693-3-/NFC-V-Tag (z. B. `ICODE SLIX`) an die Rückseite des Flippers.
- Stelle vor `Read/Write Single Block` `Set Address` und `Set Data` (Standard 4 Bytes) ein oder nutze `Read Dump`, `Write Dump` und `FF to All Block` (`.txt`-Dumps in `/ext/apps_data/ISO15693-3_Writer/`).
- Lege Hex-Werte über `Set AFI` / `Set DSFID` für Systemkennungen fest oder nutze `Lock Block`, `Lock All Blocks`, `Lock AFI` und `Lock DSFID` (alle Sperrvorgänge sind dauerhaft und unumkehrbar).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/ch4istO/unleashed-firmware/tree/dev/applications_user/iso15693_nfc_writer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/iso15693_nfc_writer)
- [← Alle Pack-Apps](/de/apps/pack/)
