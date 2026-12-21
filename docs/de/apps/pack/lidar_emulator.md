---
title: "LIDAR Emulator"
description: "Sendet Infrarot-Pulsmuster über den IR-Sender, die Signale von LIDAR- bzw. Laser-Geschwindigkeitsmessgeräten emulieren."
pack: extra
category: "Infrared"
appid: "lidar_emulator"
lastUpdated: false
original: ["https://github.com/regaly/flipperzero-lidar_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator"]
---
# LIDAR Emulator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lidar_emulator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot</span>
</div>

Sendet Infrarot-Pulsmuster über den IR-Sender, die Signale von LIDAR- bzw. Laser-Geschwindigkeitsmessgeräten emulieren.

![LIDAR Emulator-Screenshot auf dem Flipper Zero](/pack/screens/lidar_emulator.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Infrarot |
| **SD-Pfad** | `/ext/apps/Infrared/lidar_emulator.fap` |
| **Autor** | regaly |
| **Version** | `0.3` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/lidar_emulator) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/regaly/flipperzero-lidar_emulator" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Infrared → LIDAR Emulator`, wähle ein Muster unter `Predefined GUNs` oder lege unter `Settings` `IR Output` (interne IR-LED oder externes GPIO `A7`, Pin 2) und `5V on GPIO` fest.
- Ziele auf dein Testobjekt und halte `OK` gedrückt, um kontinuierlich zu senden (blaue LED leuchtet aktiv); drücke `Back` zum Beenden.
- Gedacht zum Testen der Reaktionsfähigkeit von LIDAR-Störern (kann keine Polizei-LIDARs stören; der minimale interne IR-Puls beträgt ~`2 µs` gegenüber `10–30 ns` bei echten LIDAR-Pistolen).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/regaly/flipperzero-lidar_emulator)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/lidar_emulator)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/lidar_emulator)
- [← Alle Pack-Apps](/de/apps/pack/)
