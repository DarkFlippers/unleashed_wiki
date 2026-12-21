---
title: "Vexed"
description: "Vexed – klassisches Palm-OS-Puzzlespiel."
pack: extra
category: "Games"
appid: "game_vexed"
lastUpdated: false
original: ["https://github.com/dlvoy/flipper-zero-vexed", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vexed"]
---
# Vexed

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/game_vexed.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Spiele / Puzzle</span>
</div>

Vexed – klassisches Palm-OS-Puzzlespiel.

![Vexed-Screenshot auf dem Flipper Zero](/pack/screens/game_vexed.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Spiele |
| **Unterordner** | `Puzzle` |
| **SD-Pfad** | `/ext/apps/Games/Puzzle/game_vexed.fap` |
| **Autor** | Dominik Dzienia |
| **Version** | `1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/game_vexed) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/dlvoy/flipper-zero-vexed" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Games → Puzzle → Vexed`, um alle Blöcke in möglichst wenigen Zügen abzuräumen (eigene Level gehören in `/ext/apps_data/game_vexed/extra_levels`; Punktestände liegen in `/ext/apps_data/game_vexed/scores`).
- Wähle Blöcke mit `Left`/`Right` (seitwärts wechseln) und `Up`/`Down` (nächster Block darüber/darunter).
- Kann sich ein Block nur in eine Richtung bewegen (pulsierender Rahmen + Pfeil), verschiebt `OK` ihn sofort; sind beide Richtungen möglich, drücke zuerst `OK` und dann `Left`/`Right`.
- Nicht gestützte Blöcke fallen durch Schwerkraft herab und sich berührende gleiche Blöcke explodieren; bleibt ein einzelner oder blockierter Block übrig, ist das Level verloren.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/dlvoy/flipper-zero-vexed)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vexed)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/game_vexed)
- [← Alle Pack-Apps](/de/apps/pack/)
