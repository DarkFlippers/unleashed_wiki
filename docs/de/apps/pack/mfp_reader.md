---
title: "MFP Reader"
description: "Leser, Dumper und Emulator für MIFARE Plus SL3."
pack: extra
category: "NFC"
appid: "mfp_reader"
lastUpdated: false
original: ["https://github.com/Defensor7/flipperzero-mfp-reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader"]
---
# MFP Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfp_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Leser, Dumper und Emulator für MIFARE Plus SL3.

![MFP Reader-Screenshot auf dem Flipper Zero](/pack/screens/mfp_reader.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | NFC |
| **Unterordner** | `MIFARE` |
| **SD-Pfad** | `/ext/apps/NFC/MIFARE/mfp_reader.fap` |
| **Autor** | Defensor7 |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/mfp_reader) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Defensor7/flipperzero-mfp-reader" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → NFC → MIFARE → MFP Reader`, wähle `Read card` und halte eine MIFARE-Plus-SL3-Karte an die Rückseite des Flippers für `Card Info` (UID, SAK, ATQA, ATS, BCC).
- Drücke `Right` (`Dump`) für einen Wörterbuchangriff mit mitgelieferten Standard- sowie zusätzlichen `.dic`-Dateien von der SD-Karte; ein Live-Raster markiert Sektoren, bei denen sowohl `KeyA` als auch `KeyB` gefunden wurden.
- Prüfe Blöcke unter `View dump`, speichere versionierte `.mfp`-Dumps in `/ext/apps_data/mfp_reader` oder öffne `Saved cards` zum `Emulate` oder `Delete`.
- Wähle `Writable` (speichert Schreibvorgänge des Lesers) oder `Read-only (discard)` für vollständige SL3-Emulation; reine Emulations-Dumps können auch in `/ext/mfp_emuonly` abgelegt werden.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Defensor7/flipperzero-mfp-reader)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_mfp_reader)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/mfp_reader)
- [← Alle Pack-Apps](/de/apps/pack/)
