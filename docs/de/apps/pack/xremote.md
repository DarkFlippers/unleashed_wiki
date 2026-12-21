---
title: "Cross Remote"
description: "Sendet mehrere Befehle mit einem Klick."
pack: extra
category: "Infrared"
appid: "xremote"
lastUpdated: false
original: ["https://github.com/leedave/flipper-zero-cross-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote"]
---
# Cross Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xremote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot</span>
</div>

Sendet mehrere Befehle mit einem Klick.

![Cross Remote-Screenshot auf dem Flipper Zero](/pack/screens/xremote.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Infrarot |
| **SD-Pfad** | `/ext/apps/Infrared/xremote.fap` |
| **Autor** | Leedave |
| **Version** | `3.5` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/leedave/flipper-zero-cross-remote" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Infrared → Cross Remote`, wähle `New Command Chain` und verkette `Infrared`- (`.ir` aus `/ext/infrared`), `SubGhz`- (`.sub`) und `Pause`-Schritte.
- Starte oder verwalte gespeicherte Ketten in `/ext/apps_data/xremote` über `Run Saved Command` oder `Edit / Delete Command`.
- Konfiguriere `IR time ms`, `SubG. time ms` (nur kodierte Signale; RAW wird vollständig abgespielt), `Loop transmit`, `LED FX` und `External IR & 5V on GPIO` (`pin 1`) in den Einstellungen.
- Warnung: Das Verschieben, Umbenennen oder Löschen referenzierter `.sub`-Dateien unterbricht Sub-GHz-Schritte in bestehenden Befehlsketten.

## Pack-Hinweise

Ein-Klick-Makro-Fernbedienung: sendet mehrere Infrarot-/Sub-GHz-Befehle.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/leedave/flipper-zero-cross-remote)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/cross_remote)
- [← Alle Pack-Apps](/de/apps/pack/)
