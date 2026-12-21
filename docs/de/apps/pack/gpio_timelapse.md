---
title: "[GPIO] Timelapse"
description: "Intervallometer und Fernauslöser für Kameras, die über GPIO am Flipper Zero angeschlossen sind."
pack: extra
category: "GPIO"
appid: "gpio_timelapse"
lastUpdated: false
original: ["https://github.com/theageoflove/flipperzero-zeitraffer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse"]
---
# [GPIO] Timelapse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_timelapse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Intervallometer und Fernauslöser für Kameras, die über GPIO am Flipper Zero angeschlossen sind.

![[GPIO] Timelapse-Screenshot auf dem Flipper Zero](/pack/screens/gpio_timelapse.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/gpio_timelapse.fap` |
| **Autor** | Aurelius Rosenbaum |
| **Version** | `1.2` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/gpio_timelapse) |

## Verwendung

- Verbinde einen 3-poligen Kamera-Fernauslöser (über Optokoppler wie EL817C) mit dem Flipper-GPIO und öffne `Apps → GPIO → [GPIO] Timelapse`.
- Stelle das Intervall mit `Up`/`Down` und die Bildanzahl mit `Left`/`Right` ein (`0` unendlich, `-1` `BULB`; Pfeiltasten für ±10-Schritte halten).
- Drücke `OK` für Start/Pause (3 Sekunden Vorlauf), halte `OK` für die Hintergrundbeleuchtung, `Back` zum Zurücksetzen und halte `Back` zum Beenden.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/theageoflove/flipperzero-zeitraffer)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/gpio_timelapse)
- [← Alle Pack-Apps](/de/apps/pack/)
