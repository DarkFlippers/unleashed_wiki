---
title: "Sub Duplicate Finder"
description: "Erkennt und bereinigt doppelte .sub-Dateien im Speicher."
pack: extra
category: "Sub-GHz"
appid: "sub_dup_finder"
lastUpdated: false
original: ["https://github.com/Endika/flipper-sub-dup", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup"]
---
# Sub Duplicate Finder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sub_dup_finder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Erkennt und bereinigt doppelte .sub-Dateien im Speicher.

![Sub Duplicate Finder-Screenshot auf dem Flipper Zero](/pack/screens/sub_dup_finder.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **Unterordner** | `Files` |
| **SD-Pfad** | `/ext/apps/Sub-GHz/Files/sub_dup_finder.fap` |
| **Autor** | Endika |
| **Version** | `1.3.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/sub_dup_finder) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Endika/flipper-sub-dup" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Files → Sub Duplicate Finder`, wähle `Folder:` (`..` geht nach oben) und bestätige mit `[Use this folder]` (bleibt gespeichert, Standard `/ext/subghz`).
- Starte `Find Duplicates`, um `*.sub`-Dateien eine Ebene tief im gewählten Ordner zu prüfen (Unterordner werden nicht durchsucht; max. 128 Dateien pro Scan).
- Kandidaten werden per CRC32 und Dateigröße vorgefiltert und anschließend Byte für Byte verifiziert, bevor `Delete` die gewählte `.sub`-Datei von der SD-Karte entfernt.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Endika/flipper-sub-dup)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/sub_dup_finder)
- [← Alle Pack-Apps](/de/apps/pack/)
