---
title: "DCF77 Clock Spoof"
description: "Emuliert ein DCF77-Zeitsignal mit wählbarer Uhrzeit über die RFID-Antenne und den GPIO-Pin A4."
pack: extra
category: "Tools"
appid: "dcf77_clock_spoof"
lastUpdated: false
original: ["https://github.com/molodos/dcf77-clock-spoof", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof"]
---
# DCF77 Clock Spoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77_clock_spoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Werkzeuge / Clocks</span>
</div>

Emuliert ein DCF77-Zeitsignal mit wählbarer Uhrzeit über die RFID-Antenne und den GPIO-Pin A4.

![DCF77 Clock Spoof-Screenshot auf dem Flipper Zero](/pack/screens/dcf77_clock_spoof.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Werkzeuge |
| **Unterordner** | `Clocks` |
| **SD-Pfad** | `/ext/apps/Tools/Clocks/dcf77_clock_spoof.fap` |
| **Autor** | mdaskalov & Molodos |
| **Version** | `1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/dcf77_clock_spoof) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/molodos/dcf77-clock-spoof" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → Clocks → DCF77 Clock Spoof`; platziere eine DCF77-Uhr innerhalb von `50 cm` zur RFID-Antenne (Synchronisation in 2–5 Min.) oder nutze `77.5 kHz`-PWM an GPIO `A4` (Pin 4).
- Standardsteuerung: `OK` schaltet LED-Blinken um, `Up`/`Down` wechselt zwischen `CEST` (Sommerzeit) und `CET`, und `Left`/`Right` öffnet den Bearbeitungsmodus.
- Im Bearbeitungsmodus: `Left`/`Right` wählt Stunden/Minuten/Sekunden, `Up`/`Down` ändert den Wert (Datum läuft bei Überlauf weiter), `OK` speichert und `Back` verwirft.
- Verbinde für GPIO `A4` eine Ferritantenne über einen `330 Ω`-Widerstand und Kondensator gegen `GND` (oder einen kleinen Piezo/Ohrhörer); halte die Reichweite für lokale Tests kurz.

## Pack-Hinweise

Fork von dcf77-clock-sync.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/molodos/dcf77-clock-spoof)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/dcf77_clock_spoof)
- [← Alle Pack-Apps](/de/apps/pack/)
