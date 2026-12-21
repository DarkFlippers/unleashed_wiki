---
title: "[J305] Atomic Dice Roller"
description: "Hardware-Echtzufalls-Würfel, gespeist durch Strahlungsimpulse eines externen J305-Geigerzählrohr-Moduls."
pack: extra
category: "GPIO"
appid: "flipper_atomicdiceroller"
lastUpdated: false
original: ["https://github.com/Ka3u6y6a/flipper-zero-dice", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_atomicdiceroller"]
---
# [J305] Atomic Dice Roller

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_atomicdiceroller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Hardware-Echtzufalls-Würfel, gespeist durch Strahlungsimpulse eines externen J305-Geigerzählrohr-Moduls.

![[J305] Atomic Dice Roller-Screenshot auf dem Flipper Zero](/pack/screens/flipper_atomicdiceroller.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/flipper_atomicdiceroller.fap` |
| **Autor** | Ka3u6y6a |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/dice_app) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Ka3u6y6a/flipper-zero-dice" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein externes J305-Geigerzählrohr-Modul mit `5V` (Pin 1), `GND` und Signal-Pin `A7` (Pin 2).
- Öffne `Apps → GPIO → [J305] Atomic Dice Roller`, um echte Zufallswürfel anhand eingehender Strahlungsimpulse zu werfen.
- Unterstützt die Würfeltypen `Coin`, `d4`, `d6`, `d8`, `d10`, `d12`, `d20` und `d100`.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Ka3u6y6a/flipper-zero-dice)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_atomicdiceroller)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/dice_app)
- [← Alle Pack-Apps](/de/apps/pack/)
