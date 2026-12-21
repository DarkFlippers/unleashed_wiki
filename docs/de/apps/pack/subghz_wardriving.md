---
title: "Sub-GHz WarDriving"
description: "Sammelt und speichert Sub-GHz-Signale automatisch mit einem GPS-(NMEA-UART)-Modul, basierend auf Funktionen aus der Momentum-Firmware (von @WillyJL)."
pack: base
category: "Sub-GHz"
appid: "subghz_wardriving"
lastUpdated: false
original: ["https://github.com/Dmitry422/subghz_wardriving", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving"]
---
# Sub-GHz WarDriving

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_wardriving.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sammelt und speichert Sub-GHz-Signale automatisch mit einem GPS-(NMEA-UART)-Modul, basierend auf Funktionen aus der Momentum-Firmware (von @WillyJL).

![Sub-GHz WarDriving-Screenshot auf dem Flipper Zero](/pack/screens/subghz_wardriving.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Sub-GHz |
| **SD-Pfad** | `/ext/apps/Sub-GHz/subghz_wardriving.fap` |
| **Autor** | Dmitry422 |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde ein NMEA-GPS-Modul über UART (`TX 13` / `RX 14` oder LPUART `C0`/`C1`) und öffne `Apps → Sub-GHz → Sub-GHz WarDriving`.
- Stelle `GPS source`, `GPS Baudrate`, `GPS Pins`, `Module`, `Frequency` und `Modulation` ein (optional `Bin RAW` oder `Remove Duplicates`).
- Starte den Scan, um georeferenzierte Sub-GHz-Mitschnitte automatisch in `/ext/subghz/wardriving` zu speichern.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Dmitry422/subghz_wardriving)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving)
- [← Alle Pack-Apps](/de/apps/pack/)
