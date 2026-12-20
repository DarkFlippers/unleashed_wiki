---
title: "[PMSx003] Airmon"
description: "Lettore per sensori di particolato Plantower PMSx003."
pack: extra
category: "GPIO"
appid: "airmon"
lastUpdated: false
original: ["https://github.com/3cky/flipperzero-airmon", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon"]
---
# [PMSx003] Airmon

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/airmon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lettore per sensori di particolato Plantower PMSx003.

![Screenshot di [PMSx003] Airmon su Flipper Zero](/pack/screens/airmon.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/airmon.fap` |
| **Autore** | 3cky |
| **Versione** | `1.4` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/airmon) |

## Come usarla

- Collega un sensore Plantower PMS5003/PMS7003/PMS9003: pin 1 di Flipper (5V) → 5V, pin 11 → GND, pin 13 (TX) → RX del sensore, pin 14 (RX) → TX del sensore.
- Apri `Apps → GPIO → Sensors → [PMSx003] Airmon` per attivare l'alimentazione GPIO 5V e monitorare via UART le letture live della qualità dell'aria.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/3cky/flipperzero-airmon)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/airmon)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
