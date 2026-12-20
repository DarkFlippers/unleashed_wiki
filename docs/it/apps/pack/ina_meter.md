---
title: "[INA2xx] INA Meter"
description: "Applicazione per leggere sensori TI INAxxx."
pack: extra
category: "GPIO"
appid: "ina_meter"
lastUpdated: false
original: ["https://github.com/cepetr/flipper-tina", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina"]
---
# [INA2xx] INA Meter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ina_meter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Applicazione per leggere sensori TI INAxxx.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/ina_meter.fap` |
| **Autore** | cepetr |
| **Versione** | `0.8` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/ina_meter) |

## Come usarla

- Apri `Apps → GPIO → Sensors → [INA2xx] INA Meter` e controlla `Wiring info` per collegare il sensore TI INA2xx via I2C (`C0` SCL / `C1` SDA).
- Configura `Sensor Type`, `I2C Address`, `Shunt Resistor`, `V Precision`, `I Precision` e `Averaging` (salvati in `/ext/apps_data/ina_meter/config.ini`).
- Monitora sullo schermo le misure live di tensione, corrente e potenza.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/cepetr/flipper-tina)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper-tina)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/ina_meter)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
