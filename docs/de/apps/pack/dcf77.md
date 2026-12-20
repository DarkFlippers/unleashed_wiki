---
title: "DCF77 Transmitter"
description: "Funkuhr-Emulator-Labor mit DCF77, MSF, WWVB, JJY und weiteren Signalen sowie zahlreichen Debug-Funktionen."
pack: extra
category: "Tools"
appid: "dcf77"
lastUpdated: false
original: ["https://github.com/arha/flipper-dcf77", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77"]
---
# DCF77 Transmitter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge / Clocks</span>
</div>

Funkuhr-Emulator-Labor mit DCF77, MSF, WWVB, JJY und weiteren Signalen sowie zahlreichen Debug-Funktionen.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Werkzeuge |
| **Unterordner** | `Clocks` |
| **SD-Pfad** | `/ext/apps/Tools/Clocks/dcf77.fap` |
| **Autor** | @arha |
| **Version** | `2.0` |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/dcf77) |

## Verwendung

- Öffne `Apps → Tools → Clocks → DCF77 Transmitter`, wähle ein Zeitsignal (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` oder `HBG`) unter `Signal & LF` und starte mit `Start`.
- Nutze `Advanced` für `Time warp` (Zeit anhalten, umkehren oder skalieren), `Tx Ratio` oder eine eigene LF-Frequenz (`20–200 kHz`).
- Aktiviere `SubGHz`- oder `Debug`-Ausgänge (konfigurierbares GPIO-Basisband/RF, LED, Summer); Einstellungen werden unter `/ext/apps_data/dcf77` gespeichert.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/arha/flipper-dcf77)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/dcf77)
- [← Alle Pack-Apps](/de/apps/pack/)
