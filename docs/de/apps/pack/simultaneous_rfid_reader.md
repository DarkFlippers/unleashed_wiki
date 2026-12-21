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

![Simultaneous UHF RFID Reader-Screenshot auf dem Flipper Zero](/pack/screens/simultaneous_rfid_reader.png)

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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde einen M6E-Nano-, M7E-Hecto- oder YRM1000-UHF-Leser mit Flipper-UART (`TX` Pin 13 / `RX` Pin 14) und `5V` (`pin 1`).
- Öffne `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, passe `Configure` an und starte `Read` (M6E/M7E lesen bis zu 150 Tags/s und wechseln durch mehrere Tags).
- Prüfe scrollbare EPC-, TID-, User- und Reserved-Bankdaten oder verwalte Tags unter `Saved` (`Tag Data`, `Write`, `Lock`, `Kill`, `Rename`, `Delete`).
- Gespeicherte Tags liegen in `/ext/apps_data/simultaneous_rfid_reader/`; TID-Schreiben schlägt bei gesperrten Tags fehl, und Lock/Kill sind auf M6E/M7E eingeschränkt.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Alle Pack-Apps](/de/apps/pack/)
