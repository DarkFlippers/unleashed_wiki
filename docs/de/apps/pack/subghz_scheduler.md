---
title: "Sub-GHz Scheduler"
description: "Sendet ein einzelnes oder wiederholtes Sub-GHz-Signal in einem festgelegten Intervall."
pack: base
category: "Sub-GHz"
appid: "subghz_scheduler"
lastUpdated: false
original: ["https://github.com/shalebridge/flipper-subghz-scheduler", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler"]
---
# Sub-GHz Scheduler

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_scheduler.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sendet ein einzelnes oder wiederholtes Sub-GHz-Signal in einem festgelegten Intervall.

![Sub-GHz Scheduler-Screenshot auf dem Flipper Zero](/pack/screens/subghz_scheduler.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/subghz_scheduler.fap` |
| **Autor** | Patrick Edwards |
| **Version** | `3.5` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/subghz_scheduler) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/shalebridge/flipper-subghz-scheduler" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Sub-GHz → Sub-GHz Scheduler` und wähle `New Schedule` oder `Load Schedule` (`.sch`-Dateien in `/ext/subghz_scheduler`).
- Wähle eine `.sub`-Datei oder `.txt`-Playlist und stelle `H:M:S` (`00:00:01`–`99:59:59`) ein: `Left`/`Right` wählt das Feld, `Up`/`Down` ändert den Wert, `OK` speichert, `Back` bricht ab.
- Konfiguriere Timing (`Relative` Ende-zu-Start oder `Precise` Start-zu-Start), Modus (`Normal`/`Immediate`/`One-Shot`), TX-Anzahl (`x1`–`x6`), Pause (`0–1000 ms`, `50 ms`-Schritte) und Funkmodul.
- Stelle für `.txt`-Playlists `Step` auf `All` oder `One` mit `Uniform`, `Per Line` (`00:00:00` gruppiert Zeilen) oder täglichen `Time`-Zeitplänen (`HH:MM:SS`).

## Pack-Hinweise

Neuauflage von @xMasterX mit Unterstützung für alle Schlüsseltypen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/subghz_scheduler)
- [← Alle Pack-Apps](/de/apps/pack/)
