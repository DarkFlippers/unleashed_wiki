---
title: "Weather Station"
description: "Empfängt Wetterdaten von einer großen Auswahl unterstützter Sub-1-GHz-Funksensoren."
pack: base
category: "Sub-GHz"
appid: "weather_station"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station"]
---
# Weather Station

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/weather_station.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Empfängt Wetterdaten von einer großen Auswahl unterstützter Sub-1-GHz-Funksensoren.

![Weather Station-Screenshot auf dem Flipper Zero](/pack/screens/weather_station.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | Sub-GHz |
| **Unterordner** | `Sensors` |
| **SD-Pfad** | `/ext/apps/Sub-GHz/Sensors/weather_station.fap` |
| **Version** | `2.2` |
| **Offizieller Katalog** | [Offiziell (OFW)](https://lab.flipper.net/apps/weather_station) |

## Verwendung

- Öffne `Apps → Sub-GHz → Sensors → Weather Station` und wähle `Read Weather Station`, um Sub-GHz-Wettersensoren in der Nähe zu empfangen.
- Stelle `Frequency`, `Hopping` und `Modulation` (interner oder externer CC1101) ein oder aktiviere `Lock Keyboard` für unbeaufsichtigten Empfang.
- Wähle `Read RAW File`, um Wetterpakete aus einer gespeicherten `.sub`-RAW-Aufnahme in `/ext/subghz` zu dekodieren.

## Pack-Hinweise

Unterstützung für externe Funkmodule + „Read RAW File“ (Sensoren aus einer gespeicherten Sub-GHz-RAW-Aufnahme dekodieren) von @Lechnio.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/weather_station)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/weather_station)
- [← Alle Pack-Apps](/de/apps/pack/)
