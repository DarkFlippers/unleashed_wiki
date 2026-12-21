---
title: "IR RAW Edit"
description: "Öffnet ein Infrarot-Signal (.ir), zeigt dessen Signalverlauf an, lässt Start/Ende mit den Pfeiltasten wählen und speichert den zugeschnittenen Ausschnitt als RAW-Signal."
pack: extra
category: "Infrared"
appid: "ir_raw_edit"
lastUpdated: false
original: ["https://github.com/Lechnio/IR-RAW-Edit", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit"]
---
# IR RAW Edit

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_raw_edit.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot</span>
</div>

Öffnet ein Infrarot-Signal (.ir), zeigt dessen Signalverlauf an, lässt Start/Ende mit den Pfeiltasten wählen und speichert den zugeschnittenen Ausschnitt als RAW-Signal.

![IR RAW Edit-Screenshot auf dem Flipper Zero](/pack/screens/ir_raw_edit.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Infrarot |
| **SD-Pfad** | `/ext/apps/Infrared/ir_raw_edit.fap` |
| **Autor** | Lechnio |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/ir_raw_edit) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Lechnio/IR-RAW-Edit" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Infrared → IR RAW Edit` und wähle `Select .ir file` aus `/ext/infrared` oder `Merge .ir signals` (reine Analyse/Bearbeitung – sendet niemals IR).
- Findet automatisch den längsten sauberen Frame mit `A`/`B`-Markern, wechselt beim Hineinzoomen unter ~`40 ms` von der Hüllkurven- (Flankendichte) zur echten Rechteckansicht und bietet oben eine Übersichtsleiste.
- Halte `OK` für das Aktionsmenü, um den A..B-Abschnitt mit `Save` als neue `.ir` zu sichern, Frames via `Decode` mit Firmware-Dekodern zu prüfen, Mittelstücke auszuschneiden oder Änderungen rückgängig zu machen.
- Konfiguriere `Normalize jitter`, `Merge gap` und `Repeat` unter `Config` oder füge Tasten aus mehreren `.ir`-Dateien zu einem abspielbaren RAW-Signal zusammen.

## Pack-Hinweise

Gespeicherte .ir-Signale zuschneiden, schneiden, rückgängig machen und zusammenführen, Jitter normalisieren, Auswahl dekodieren und als RAW oder dekodiert speichern.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Lechnio/IR-RAW-Edit)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_raw_edit)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/ir_raw_edit)
- [← Alle Pack-Apps](/de/apps/pack/)
