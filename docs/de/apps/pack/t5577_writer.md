---
title: "T5577 Raw Writer"
description: "Schreibt rohe Konfigurations- und Datenblöcke direkt auf T5577-125-kHz-RFID-Tags."
pack: extra
category: "RFID"
appid: "t5577_writer"
lastUpdated: false
original: ["https://github.com/zinongli/T5577_Raw_Writer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer"]
---
# T5577 Raw Writer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_writer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Schreibt rohe Konfigurations- und Datenblöcke direkt auf T5577-125-kHz-RFID-Tags.

![T5577 Raw Writer-Screenshot auf dem Flipper Zero](/pack/screens/t5577_writer.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | RFID |
| **SD-Pfad** | `/ext/apps/RFID/t5577_writer.fap` |
| **Autor** | Torron |
| **Version** | `1.2` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/t5577_writer) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/zinongli/T5577_Raw_Writer" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → RFID → T5577 Raw Writer` und wähle `Config`, um Modulation, RF-Takt, Blockanzahl und Blockdaten einzustellen, oder `Load` für eine `.t5577`-Datei.
- Halte einen 125-kHz-T5577-Tag an die Rückseite des Flippers und wähle `Write` oder sichere das Layout mit `Save`.
- Hinweis: Die `.t5577`-Konfiguration wird ausschließlich aus Block-0-Daten gelesen – das Bearbeiten der Textzeilen (`Modulation`, `RF Clock`, `Number of User Blocks`) in der Datei hat keine Wirkung.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/zinongli/T5577_Raw_Writer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/t5577_raw_writer)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/t5577_writer)
- [← Alle Pack-Apps](/de/apps/pack/)
