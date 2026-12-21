---
title: "Z5Flip"
description: "Z5Flip: Schlüsseldatenbank-Editor für IronLogic Z-5R."
pack: extra
category: "GPIO"
appid: "z5flip"
lastUpdated: false
original: ["https://github.com/Tobirg/z5flip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip"]
---
# Z5Flip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/z5flip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Z5Flip: Schlüsseldatenbank-Editor für IronLogic Z-5R.

![Z5Flip-Screenshot auf dem Flipper Zero](/pack/screens/z5flip.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Programmers` |
| **SD-Pfad** | `/ext/apps/GPIO/Programmers/z5flip.fap` |
| **Autor** | Tobirg |
| **Version** | `1.0` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/z5flip) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/Tobirg/z5flip" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Trenne die 12V-Stromversorgung des Z-5R und verbinde seine 2×4-Jumperleiste: `2` (`SDA`)→`C1` (`pin 15`), `6` (`SCL`)→`C0` (`pin 16`), `5` (EEPROM-Strom)→`5V` (`pin 1`), `7`/`8`→`GND` (`pin 18`); lass Pin `1` unverbunden.
- Öffne `Apps → GPIO → Programmers → Z5Flip` (`Info / connection` zeigt die Belegung) und starte `Read: controller / file` (sichert automatisch `controller_last.bin` oder lädt 4/8-KB-`.bin` aus `/ext/apps_data/z5flip/`).
- Nutze unter `Base` `Add key` (Normal/Master/Blocking/Inactive per DS1990-iButton, EM4100/H10301-RFID, `.ibtn`/`.rfid` oder 12 Hex-Ziffern) sowie `Set open time`.
- Nutze `Edit keys list` zum Filtern, Typändern, Löschen oder Exportieren nach `/ext/ibutton/` und `/ext/lfrfid/`, dann `Save to: controller / file / both` (verifiziert mit Backup-Abfrage) oder `Erase controller`.

## Pack-Hinweise

Liest, bearbeitet und schreibt Schlüsseldatenbanken von IronLogic-Z-5R-Zutrittscontrollern direkt über I2C-EEPROM (24C64/24C32), inklusive BaseZ5R-`.bin`-Import/Export und `.ibtn`/`.rfid`-Schlüsselexport.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/Tobirg/z5flip)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/z5flip)
- [← Alle Pack-Apps](/de/apps/pack/)
