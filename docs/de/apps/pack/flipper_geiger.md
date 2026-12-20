---
title: "[J305] Geiger Counter"
description: "Funktioniert mit einer J305-Geigerzählröhre auf einer externen Platine."
pack: extra
category: "GPIO"
appid: "flipper_geiger"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-geigercounter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger"]
---
# [J305] Geiger Counter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_geiger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Funktioniert mit einer J305-Geigerzählröhre auf einer externen Platine.

![[J305] Geiger Counter-Screenshot auf dem Flipper Zero](/pack/screens/flipper_geiger.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/GPIO/Sensors/flipper_geiger.fap` |
| **Autor** | @nmrr |
| **Version** | `1.5` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/flipper_geiger) |

## Verwendung

- Verbinde eine externe J305-Geigerzähler-Platine mit `5V` (Pin 1), `GND` und Impulseingang `A7` (Pin 2).
- Öffne `Apps → GPIO → Sensors → [J305] Geiger Counter` für Live-Zählwerte; Protokolle mit Zeitstempel werden als `/ext/geiger-*.csv` gespeichert.

## Pack-Hinweise

Funktioniert mit externem Modul!

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/nmrr/flipperzero-geigercounter)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipper_geiger)
- [← Alle Pack-Apps](/de/apps/pack/)
