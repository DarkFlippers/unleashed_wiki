---
title: "Dallas Tester"
description: "Nur-Lese-Tester für Dallas-iButton-Schlüssel und -Rohlinge: misst die 1-Wire-Presence-Detect-Low-Zeit (tPDL) mit dem DWT-Zykluszähler inklusive Bereich/Jitter, tPDH und Familiencode. Beschreibt den Schlüssel niemals."
pack: base
category: "iButton"
appid: "dallas_tester"
lastUpdated: false
original: ["https://github.com/DarkFlippers/flipper-dallas-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester"]
---
# Dallas Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dallas_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Nur-Lese-Tester für Dallas-iButton-Schlüssel und -Rohlinge: misst die 1-Wire-Presence-Detect-Low-Zeit (tPDL) mit dem DWT-Zykluszähler inklusive Bereich/Jitter, tPDH und Familiencode. Beschreibt den Schlüssel niemals.

![Dallas Tester-Screenshot auf dem Flipper Zero](/pack/screens/dallas_tester.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | iButton |
| **SD-Pfad** | `/ext/apps/iButton/dallas_tester.fap` |
| **Autor** | mishamyte |
| **Version** | `0.1` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Öffne `Apps → iButton → Dallas Tester` und wähle `Test` (reines Messgerät im Nur-Lese-Modus; beschreibt niemals Schlüssel).
- Halte einen Dallas-iButton-Schlüssel oder -Rohling (DS1990A, RW1990, TM1990) an die iButton-Kontakte des Flippers.
- Prüfe `FAM` (`01` für DS1990), `CRC ok` und den Median von `tPDL` (~100–160 µs spricht für einen zuverlässigen Rohling bei strengen Gegensprechanlagen).

## Pack-Hinweise

Nur-Lese-Messgerät für tPDL & Familiencode bei iButton-/Dallas-Schlüsseln und -Rohlingen (DS1990A, RW1990, TM1990 …).

## Bezug & Installation

Im Standard-Build und im e-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Alle Pack-Apps](/de/apps/pack/)
