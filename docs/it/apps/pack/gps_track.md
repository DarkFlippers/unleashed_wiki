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

![Screenshot di GPS Track su Flipper Zero](/pack/screens/gps_track.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/xumbax/GPS-Track" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo GPS NMEA 0183 ai GPIO di Flipper: `VCC` → pin `9` (`3.3V`), `GND` → pin `11`, GPS `TX` → pin `14` (`RX`) e opzionalmente GPS `RX` → pin `13` (`TX`).
- Apri `Apps → GPIO → GPS → GPS Track` per vedere coordinate, velocità, rotta, altitudine, satelliti e ora locale; il LED lampeggia rosso (nessun segnale), blu (segnale senza fix) o verde (fix).
- Usa `Breadcrumbs (CRUMBS)` per registrare automaticamente punti (1 min dopo il fix, poi ogni 10 min / ≥50 m) e tornare indietro con freccia + LED (verde <15°, giallo/ciano 15–45°, magenta/blu 45–90°, rosso >90°).
- Supporta misura dell'area (fino a 30 vertici adattivi in v2.0) o diagnostica dump NMEA (v1.0); i dati vengono salvati in `/ext/apps_data`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/xumbax/GPS-Track)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gps_track)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
