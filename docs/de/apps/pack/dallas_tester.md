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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/DarkFlippers/flipper-dallas-tester" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → iButton → Dallas Tester`, wähle `Test` (reines Lese-Messgerät, schreibt niemals) und halte einen DS1990A/RW1990/TM1990-Schlüssel oder Rohling an die iButton-Kontakte des Flippers.
- Prüfe `FAM` (`01` für DS1990), `CRC ok`, Median-`tPDL` (`~100–160 µs` sind gesund; Klone um `80–90 µs` scheitern an strengen Gegensprechanlagen wie Vizit), `lo`-`hi`-Spanne und `sdN`-Jitter (`sd0`–`sd2` ist stabil).
- Zeigt außerdem die Median-`tPDH`-Verzögerung und `n=N` gültige Pulse aus 24 Resets pro Durchlauf an.
- Ein einzelnes grünes LED-Blinken bestätigt die Schlüsselerkennung; `Bus low / Check contacts` weist auf einen kurzgeschlossenen oder blockierten 1-Wire-Bus hin.

## Pack-Hinweise

Nur-Lese-Messgerät für tPDL & Familiencode bei iButton-/Dallas-Schlüsseln und -Rohlingen (DS1990A, RW1990, TM1990 …).

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Alle Pack-Apps](/de/apps/pack/)
