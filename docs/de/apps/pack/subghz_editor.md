---
title: "Sub-GHz Editor"
description: "Sub-GHz-Editor: Bearbeite Frequenz-Presets, eigene Frequenzen und Schlüsselcodes in gespeicherten Sub-GHz-Dateien."
pack: extra
category: "Sub-GHz"
appid: "subghz_editor"
lastUpdated: false
original: ["https://github.com/vazgen3201/flipper-subghz-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor"]
---
# Sub-GHz Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Sub-GHz-Editor: Bearbeite Frequenz-Presets, eigene Frequenzen und Schlüsselcodes in gespeicherten Sub-GHz-Dateien.

![Sub-GHz Editor-Screenshot auf dem Flipper Zero](/pack/screens/subghz_editor.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Sub-GHz |
| **Unterordner** | `Files` |
| **SD-Pfad** | `/ext/apps/Sub-GHz/Files/subghz_editor.fap` |
| **Autor** | Vazgen Grigoryan |
| **Version** | `1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/subghz_editor) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/vazgen3201/flipper-subghz-editor" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Files → Sub-GHz Editor` und wähle `Open .sub File` aus `/ext/subghz` (oder öffne eine `.sub` direkt über den Dateimanager).
- Prüfe `Proto:`, schalte Standard-Frequenzpresets (`315`–`915 MHz`) durch oder gib einen eigenen Hz-/MHz-Wert innerhalb der CC1101-Bänder ein (`300–348`, `387–464`, `779–928 MHz`).
- Bearbeite die hexadezimale `Key:`-Payload direkt auf dem Gerät mit Live-Hex-Validierung.
- Wähle `Save (Overwrite)`, um die Datei direkt zu aktualisieren, oder `Save As Copy` für eine separate `_edit.sub`-Kopie.

## Pack-Hinweise

Frequenz-Preset, eigene Frequenz und Hex-Schlüsselcode gespeicherter .sub-Dateien bearbeiten, direkt überschreiben oder als Kopie speichern.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/vazgen3201/flipper-subghz-editor)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/subghz_editor)
- [← Alle Pack-Apps](/de/apps/pack/)
