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

- Öffne `Apps → Sub-GHz → Sub-GHz Scheduler` und wähle `New Schedule` (oder `Load Schedule` für `.sch`-Dateien in `/ext/subghz_scheduler`).
- Wähle eine `.sub`-Datei oder `.txt`-Playlist und stelle das `H:M:S`-Intervall ein (`Left`/`Right` Feld, `Up`/`Down` Wert, `OK` speichern).
- Konfiguriere vor dem Start Timing (`Relative`/`Precise`), Modus (`Normal`/`Immediate`/`One-Shot`), TX-Anzahl (`x1`–`x6`) und Verzögerung.

## Pack-Hinweise

Neuauflage von @xMasterX mit Unterstützung für alle Schlüsseltypen.

## Bezug & Installation

Im Standard-Build und im e-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/subghz_scheduler)
- [← Alle Pack-Apps](/de/apps/pack/)
