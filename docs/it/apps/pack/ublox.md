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

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `GPS` |
| **Percorso SD** | `/ext/apps/GPIO/GPS/ublox.fap` |
| **Autore** | liamur |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/ublox) |

## Come usarla

- Apri `Apps → GPIO → GPS → u-blox GPS` e controlla `Wiring` per collegare un modulo GPS u-blox su I2C (`C0` SCL / `C1` SDA).
- Seleziona `Data Display` per la telemetria live, `Sync Time to GPS` per sincronizzare l'orologio di Flipper o regola `Refresh Rate`, `Display Mode`, `Platform Model` e `Odo Mode`.
- Le tracce GPS registrate vengono salvate in formato `.kml`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/liamhays/ublox)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ublox)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/ublox)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
