---
title: "Genie Door Recorder"
description: "Extrahiert Codes einer Genie-Garagentor-Fernbedienung in eine .GNE-Datei und sendet eine .GNE-Datei wieder an einen Genie-Garagentorantrieb."
pack: extra
category: "Sub-GHz"
appid: "genie_record"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder"]
---
# Genie Door Recorder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/genie_record.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Extrahiert Codes einer Genie-Garagentor-Fernbedienung in eine .GNE-Datei und sendet eine .GNE-Datei wieder an einen Genie-Garagentorantrieb.

![Genie Door Recorder-Screenshot auf dem Flipper Zero](/pack/screens/genie_record.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/genie_record.fap` |
| **Autor** | jamisonderek |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/genie_record) |

## Verwendung

- Öffne `Apps → Sub-GHz → Genie Door Recorder` und konfiguriere `Frequency` und `Genie File` unter `Config`.
- Wähle `Learn`, um Codes einer Genie-Garagenfernbedienung in eine `.GNE`-Datei auszulesen, und `Send`, um sie an den Toröffner zu senden.
- Dateien werden unter `/ext/apps_data` (`.txt` / `.GNE`) gespeichert; GPIO `A7 (pin 2)` wird für Signal-I/O unterstützt.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/jamisonderek/flipper-zero-tutorials)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/genie_record)
- [← Alle Pack-Apps](/de/apps/pack/)
