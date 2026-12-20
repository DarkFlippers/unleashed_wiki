---
title: "GPS Track"
description: "Tracker GPS NMEA con navigazione a traccia (breadcrumb)."
pack: extra
category: "GPIO"
appid: "gps_track"
lastUpdated: false
original: ["https://github.com/xumbax/GPS-Track", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track"]
---
# GPS Track

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gps_track.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Tracker GPS NMEA con navigazione a traccia (breadcrumb).

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `GPS` |
| **Percorso SD** | `/ext/apps/GPIO/GPS/gps_track.fap` |
| **Autore** | xumbax |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un ricevitore GPS NMEA esterno alla UART di Flipper (`TX` 13 / `RX` 14) e a 5V (pin 1).
- Apri `Apps → GPIO → GPS → GPS Track` per vedere i fix GPS live e seguire la navigazione a percorso; i dati vengono salvati in `/ext/apps_data`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/xumbax/GPS-Track)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
