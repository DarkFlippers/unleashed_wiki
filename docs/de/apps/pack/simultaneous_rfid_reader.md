---
title: "Simultaneous UHF RFID Reader"
description: "Simultaneous-UHF-RFID-Leser mit Unterstützung für Leser der Serien M6E Nano, M7E Hecto und YRM1000. Liest bis zu 150 UHF-Tags pro Sekunde [mit ThingMagic-Lesern]!"
pack: extra
category: "GPIO"
appid: "simultaneous_rfid_reader"
lastUpdated: false
original: ["https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader"]
---
# Simultaneous UHF RFID Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/simultaneous_rfid_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Simultaneous-UHF-RFID-Leser mit Unterstützung für Leser der Serien M6E Nano, M7E Hecto und YRM1000. Liest bis zu 150 UHF-Tags pro Sekunde [mit ThingMagic-Lesern]!

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `UHF` |
| **SD-Pfad** | `/ext/apps/GPIO/UHF/simultaneous_rfid_reader.fap` |
| **Autor** | @RileyHaffner |
| **Version** | `1.1.2` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/simultaneous_rfid_reader) |

## Verwendung

- Verbinde einen ThingMagic M6E Nano, M7E Hecto oder YRM1000 UHF-Leser mit Flipper-UART (`TX` 13 / `RX` 14) und 5V (Pin 1).
- Öffne `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, passe Einstellungen unter `Configure` an und wähle `Read` zum Erfassen von Tags.
- Nutze `Saved`, um Tags über `Tag Data`, `Write`, `Lock`, `Kill`, `Rename` oder `Delete` zu verwalten; gespeicherte EPCs liegen in `/ext/apps_data/simultaneous_rfid_reader/`.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Alle Pack-Apps](/de/apps/pack/)
