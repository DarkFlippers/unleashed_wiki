---
title: "MQ-3 Alcometer"
description: "Etilometro basato su sensore MQ-3 con calibrazione dinamica dello zero e scala del livello di alcolemia."
pack: extra
category: "GPIO"
appid: "alcohol_sensor"
lastUpdated: false
original: ["https://github.com/serjantlk/MQ-3-Alcometer", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer"]
---
# MQ-3 Alcometer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/alcohol_sensor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Etilometro basato su sensore MQ-3 con calibrazione dinamica dello zero e scala del livello di alcolemia.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/alcohol_sensor.fap` |
| **Autore** | Serjantlk |
| **Versione** | `1.0.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un modulo sensore alcol MQ-3 esterno a 5V (pin 1), GND e ai GPIO (`A7` pin 2 / `C3` pin 7) di Flipper.
- Apri `Apps → GPIO → Sensors → MQ-3 Alcometer`, attendi che la calibrazione dinamica dello zero si stabilizzi e verifica la lettura del soffio sulla scala.
- Le letture vengono registrate in `/ext/apps_data/alcohol_sensor/measuring.log`.

## Note del pacchetto

Etilometro funzionante con modulo esterno sensore di alcol MQ-3.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/serjantlk/MQ-3-Alcometer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
