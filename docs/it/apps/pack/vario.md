---
title: "[BME280] Vario"
description: "Variometro per parapendio ed escursionismo con sensore di pressione BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Variometro per parapendio ed escursionismo con sensore di pressione BME280.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Autore** | xumbax |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un sensore di pressione BME280 via I2C (`C0` SCL, `C1` SDA, `3.3V`, `GND`).
- Apri `Apps → GPIO → Sensors → [BME280] Vario` per monitorare velocità di salita/discesa e altitudine; i log di sessione vengono salvati in `/ext/VarioLog.csv`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/xumbax/flipper-vario)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
