---
title: "FlipIRFreq"
description: "Sendet Infrarotsignale im Trägerfrequenz- oder Niederfrequenz-Pulsmodus als Burst- oder Dauerausgabe."
pack: extra
category: "Infrared"
appid: "flipirfreq"
lastUpdated: false
original: ["https://github.com/jsammarco/FlipIRFreq", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq"]
---
# FlipIRFreq

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipirfreq.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">Infrarot</span>
</div>

Sendet Infrarotsignale im Trägerfrequenz- oder Niederfrequenz-Pulsmodus als Burst- oder Dauerausgabe.

![FlipIRFreq-Screenshot auf dem Flipper Zero](/pack/screens/flipirfreq.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | Infrarot |
| **SD-Pfad** | `/ext/apps/Infrared/flipirfreq.fap` |
| **Autor** | jsammarco |
| **Version** | `0.2` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/jsammarco/FlipIRFreq" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Öffne `Apps → Infrared → FlipIRFreq` und stelle `Signal Type` auf `CARR` (`10 kHz`–`1 MHz`) oder `PULSE` (`10.0 Hz`–`500.0 Hz`).
- Stelle `Frequency` mit `Left`/`Right` ein (`CARR`: Tippen ±`100 Hz`, Halten ±`1 kHz`; `PULSE`: Tippen ±`0.1 Hz`, Halten ±`1.0 Hz`), dazu `Duty Cycle` (`1%`–`99%`) und `Burst Time` (`1 ms`–`5000 ms` in `BURST` vs. `CONT`).
- Wähle `IR Output` (`AUTO`, `INT` oder `EXT` an GPIO `PA7` Pin 2) und aktiviere `Transmit` (wechselt während des Sendens auf `STOP`).
- Einstellungen bleiben über Neustarts hinweg in `/ext/apps_data/flipirfreq/flipirfreq.settings` gespeichert.

## Pack-Hinweise

Sendet Infrarot im Trägerfrequenz- oder Niederfrequenz-Pulsmodus mit einstellbarer Frequenz, Tastverhältnis und Ausgabemodus.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/jsammarco/FlipIRFreq)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq)
- [← Alle Pack-Apps](/de/apps/pack/)
