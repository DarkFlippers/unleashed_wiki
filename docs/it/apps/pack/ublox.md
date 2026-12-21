---
title: "u-blox GPS"
description: "App per visualizzare e registrare dati da moduli GPS u-blox via I2C."
pack: extra
category: "GPIO"
appid: "ublox"
lastUpdated: false
original: ["https://github.com/liamhays/ublox", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox"]
---
# u-blox GPS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ublox.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

App per visualizzare e registrare dati da moduli GPS u-blox via I2C.

![Screenshot di u-blox GPS su Flipper Zero](/pack/screens/ublox.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `GPS` |
| **Percorso SD** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Autore** | liamur |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/ublox) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/liamhays/ublox" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un GPS u-blox UBX v15+ (es. SAM-M8Q, NEO-M9N, MAX-M10S) via I2C: `3V3` (Rosso), `GND` (Nero), `C1` `SDA` (Blu) e `C0` `SCL` (Giallo).
- Apri `Apps → GPIO → GPS → u-blox GPS` e seleziona `Data Display` per la telemetria live (vista completa `Handheld` o caratteri grandi `Car`, usando le unità metriche/imperiali di Flipper).
- Premi `Right` nella schermata dati per attivare/disattivare il tracciamento `.kml`, oppure usa `Sync Time to GPS` dal menu per sincronizzare l'orologio di Flipper.
- Regola `Refresh Rate`, `Display Mode`, `Platform Model` e `Odo Mode` nell'app (controlla `Wiring` in qualsiasi momento per il pinout).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/liamhays/ublox)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/ublox)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
