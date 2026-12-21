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

![Screenshot di MQ-3 Alcometer su Flipper Zero](/pack/screens/alcohol_sensor.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/serjantlk/MQ-3-Alcometer" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo MQ-3: `VCC` → pin 1 (`5V`), `GND` → pin 8 (`GND`), `HEATER` → `A7` (pin 2), `AOUT` → `C3` (pin 7, ADC; usa un partitore di tensione affinché `AOUT` non superi mai `2.048V`).
- Apri `Apps → GPIO → Sensors → MQ-3 Alcometer`, premi `OK` per i 30 secondi di preriscaldamento con auto-calibrazione dello zero, poi premi di nuovo `OK` e soffia durante la misura di 10 secondi.
- Il risultato mostra la concentrazione di picco, una scala di alcolemia a 5 livelli (da `Sober` a `Critical`) e il tempo stimato per tornare sobrio; il riscaldatore si spegne automaticamente dopo 60 s di inattività.
- Controlli: `OK` avvia un nuovo test, `Back` torna indietro/esce, `Left` apre il registro misure (`Up`/`Down` scorrono, `OK` cancella con conferma).
- Le misurazioni vengono accodate in `/ext/apps_data/alcohol_sensor/measuring.log` nel formato `DD.MM.YY HH:MM - X.XXX mg/l`.

## Note del pacchetto

Etilometro funzionante con modulo esterno sensore di alcol MQ-3.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/serjantlk/MQ-3-Alcometer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mq3_alcometer)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
