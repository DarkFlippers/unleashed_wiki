---
title: "Pot Tester"
description: "Testet passive Potentiometer und analysiert ihr elektrisches Verhalten."
pack: extra
category: "GPIO"
appid: "gbhobbytech_pot_tester"
lastUpdated: false
original: ["https://github.com/gbhobbytech/flipper-pot-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester"]
---
# Pot Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_pot_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Testet passive Potentiometer und analysiert ihr elektrisches Verhalten.

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Autor** | Enlighten Tech |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

- Verbinde ein passives Potentiometer mit Flipper `B2` (Pin 6, Pull-up), `C3` (Pin 7, ADC) und GND.
- Öffne `Apps → GPIO → Testers → Pot Tester` für die Live-Positionsanzeige sowie eine 3-Pass-Sweep-Analyse zur Bestimmung von Widerstand und Kennlinie.
- Kalibriere mit einem Referenzwiderstand; Kalibrierdaten werden in `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin` gespeichert.

## Pack-Hinweise

Passiver Potentiometer-Tester (PB2 Pull-up + PC3 ADC) – Live-Positionsanzeige, 3-Pass-Sweep-Analyse, Widerstands-/Kennlinien-Erkennung und Referenzwiderstands-Kalibrierung.

## Bezug & Installation

Im e-Build von Unleashed vorinstalliert. Um sie zu einem Standard- oder c-Build hinzuzufügen, das Extra-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/gbhobbytech/flipper-pot-tester)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Alle Pack-Apps](/de/apps/pack/)
