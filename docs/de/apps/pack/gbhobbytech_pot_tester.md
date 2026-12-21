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

![Pot Tester-Screenshot auf dem Flipper Zero](/pack/screens/gbhobbytech_pot_tester.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Autor** | Enlighten Tech |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/gbhobbytech/flipper-pot-tester" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein isoliertes, spannungsloses Potentiometer mit Pin `6` (`PB2`, außen/VCC), Pin `7` (`PC3`, Schleifer) und Pin `8` (`GND`, außen/GND) – lege niemals externe Spannung an und schließe keine versorgten/digitalen Module an.
- Öffne `Apps → GPIO → Testers → Pot Tester` und drücke im Hauptmenü doppelt `OK` für die Anschlussanleitung (`Left`/`Right` blättert in der Hilfe).
- Wähle `Live Test` (Endanschläge erfassen, Live-Position/ADC; `OK` halten zum Neukalibrieren), `Sweep Analysis` (3 gleichmäßige 3–5-s-Durchläufe für verdächtige Bereiche) oder `Identify Pot` (Endanschläge + Mittelpunkt für Widerstand/Kennlinie).
- Entferne für `Calibration` das Poti, verbinde einen `4.7`-, `10`-, `22`- oder `47 kΩ`-Widerstand zwischen Pin `6`+`7` (gebrückt) und Pin `8` und erfasse den Wert; speichert in `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Pack-Hinweise

Passiver Potentiometer-Tester (PB2 Pull-up + PC3 ADC) – Live-Positionsanzeige, 3-Pass-Sweep-Analyse, Widerstands-/Kennlinien-Erkennung und Referenzwiderstands-Kalibrierung.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/gbhobbytech/flipper-pot-tester)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Alle Pack-Apps](/de/apps/pack/)
