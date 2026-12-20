---
title: "YRM100X_PRO"
description: "UHF-RFID-Toolkit zum Lesen, Schreiben, Klonen und Verwalten von Tags."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

UHF-RFID-Toolkit zum Lesen, Schreiben, Klonen und Verwalten von Tags.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `UHF` |
| **SD-Pfad** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Autor** | @AlexeySmirnov74 |
| **Version** | `1.7` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/yrm100x_pro) |

## Verwendung

- Verbinde ein YRM100X-UHF-RFID-Modul mit Flipper-UART (`TX` 13 / `RX` 14) und 5V (Pin 1).
- Öffne `Apps → GPIO → UHF → YRM100X_PRO`, passe `Configure` an und starte `Read (Single)`, `Read (Multi)`, `Read Full` oder `Read Forever`.
- Nutze `Get Info Bank on Tag`, `Check TAG Rewritable` und `Saved Dumps` zum Schreiben, Klonen, Sperren oder Deaktivieren von Tags; Daten liegen in `/ext/apps_data/yrm100x_pro/`.

## Pack-Hinweise

UHF-RFID-Toolkit zum Lesen, Schreiben, Klonen, Sperren und Deaktivieren (Kill) für das YRM100X-Modul.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/yrm100x_pro)
- [← Alle Pack-Apps](/de/apps/pack/)
