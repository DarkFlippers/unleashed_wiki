---
title: "[J305] Geiger Counter"
description: "Funziona con un tubo Geiger J305 su scheda esterna."
pack: extra
category: "GPIO"
appid: "flipper_geiger"
lastUpdated: false
original: ["https://github.com/nmrr/flipperzero-geigercounter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger"]
---
# [J305] Geiger Counter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_geiger.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Funziona con un tubo Geiger J305 su scheda esterna.

![Screenshot di [J305] Geiger Counter su Flipper Zero](/pack/screens/flipper_geiger.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/flipper_geiger.fap` |
| **Autore** | @nmrr |
| **Versione** | `1.5` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/flipper_geiger) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/nmrr/flipperzero-geigercounter" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega una scheda contatore Geiger J305 esterna a `5V` (pin 1), `GND` e ingresso impulsi `A7` (pin 2); ponticella `A4` con `A7` per testare l'app senza scheda Geiger.
- Apri `Apps → GPIO → Sensors → [J305] Geiger Counter` per vedere conteggi live, grafici auto-scalati e vari livelli di zoom; i log con timestamp vengono salvati come `/ext/geiger-*.csv`.
- Il tubo J305 rileva solo raggi beta e gamma (non alfa); le letture `Sv`/`Rad` usano un fattore di conversione gamma `0.0081` e sono approssimative.

## Note del pacchetto

funziona con modulo esterno!

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/nmrr/flipperzero-geigercounter)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper_geiger)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipper_geiger)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
