---
title: "I2C BMS Reader"
description: "Lettore di batterie SBS e strumento di servizio per controller TI BQ30/BQ40."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Lettore di batterie SBS e strumento di servizio per controller TI BQ30/BQ40.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/battery_reader.fap` |
| **Autore** | gazirov |
| **Versione** | `0.4.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega l'interfaccia SMBus/I2C di una batteria smart TI BQ30/BQ40 ai pin `C0` (pin 16, SCL), `C1` (pin 15, SDA) e GND di Flipper.
- Apri `Apps → GPIO → I2C BMS Reader` per leggere le metriche SBS della batteria ed eseguire operazioni di servizio.

## Note del pacchetto

Lettore/strumento di servizio per batterie SBS con controller TI BQ30/BQ40 (via I2C).

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/gazirov/battery_reader)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
