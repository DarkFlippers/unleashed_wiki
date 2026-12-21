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

![DCF77 Transmitter-Screenshot auf dem Flipper Zero](/pack/screens/dcf77.png)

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

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/arha/flipper-dcf77" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Tools → Clocks → DCF77 Transmitter`, wähle ein Protokoll (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` oder `HBG`) unter `Signal & LF` und starte mit `Start`.
- Nutze `Advanced` für `Time warp` (Pausieren, Rückwärtslauf oder Skalieren von Minuten pro Echtsekunde), `Tx Ratio` (`x/y`-Frames zur Simulation schlechten Empfangs) oder benutzerdefinierte LF-Frequenz (`20–200 kHz`).
- Die interne LF-Reichweite bei `77.5 kHz` ist sehr gering; probiere `125 kHz` (Resonanzfrequenz des Flippers) direkt an der Uhr oder schließe einen abgestimmten Ferritstab/Transistortreiber an den GPIO-RF-Ausgang an.
- Aktiviere `SubGHz` (hörbar am Handfunkgerät) oder `Debug`-Ausgänge (konfigurierbares GPIO-Basisband/RF, LED, Summer); Einstellungen werden in `/ext/apps_data/dcf77` gespeichert.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/arha/flipper-dcf77)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/dcf77)
- [← Alle Pack-Apps](/de/apps/pack/)
