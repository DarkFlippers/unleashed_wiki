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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/AlexeySmirnov74/YRM100X_PRO" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein YRM100-/YRM100X-UHF-Modul per 5-adrigem USART (gekreuztes `TX`/`RX` an `pin 13`/`14`, `VCC` an `pin 1` `5V`).
- Öffne `Apps → GPIO → UHF → YRM100X_PRO`, stelle Leseroptionen in `Configure` ein und starte `Read (Single)`, `Read (Multi)`, `Read Full` oder `Read Forever`.
- Nutze `Get Info Bank on Tag`, `Check TAG Rewritable` und `Saved Dumps` (`/ext/apps_data/yrm100x_pro/`), um EPC-, TID-, User- und Reserved-Bänke zu prüfen, zu bearbeiten, zu sperren, zu deaktivieren oder selektiv zu klonen.
- Starte `Test UMI Auto`, um reversible `PC3000`/`PC3400`-Marker für unterstützte TID-Modelle zu erlernen; Klonen prüft Zielbankgrößen, verifiziert Schreibvorgänge und macht Fehler rückgängig.

## Pack-Hinweise

UHF-RFID-Toolkit zum Lesen, Schreiben, Klonen, Sperren und Deaktivieren (Kill) für das YRM100X-Modul.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/yrm100x_pro)
- [← Alle Pack-Apps](/de/apps/pack/)
