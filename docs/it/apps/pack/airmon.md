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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/3cky/flipperzero-airmon" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un sensore Plantower `PMS5003`/`PMS7003`/`PMS9003`: pin 1 di Flipper (`5V`) → pin 1 del sensore (`5V`), pin 11 (`GND`) → pin 2 (`GND`), pin 13 (`TX`) → pin 4 (`RX`), pin 14 (`RX`) → pin 5 (`TX`).
- Apri `Apps → GPIO → Sensors → [PMSx003] Airmon` per attivare l'alimentazione GPIO a 5V e monitorare in tempo reale PM1.0/PM2.5/PM10 e AQI calcolato.
- Premi `Left`/`Right` per passare tra le viste PM e AQI; il LED di Flipper lampeggia a ogni lettura nel colore corrispondente all'AQI corrente.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/3cky/flipperzero-airmon)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/airmon)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/airmon)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
