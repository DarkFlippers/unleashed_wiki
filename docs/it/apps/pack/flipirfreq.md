---
title: "FlipIRFreq"
description: "Trasmette segnali IR in modalità portante o a impulsi a bassa frequenza, con uscita a burst o continua."
pack: extra
category: "Infrared"
appid: "flipirfreq"
lastUpdated: false
original: ["https://github.com/jsammarco/FlipIRFreq", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq"]
---
# FlipIRFreq

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipirfreq.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Infrarossi</span>
</div>

Trasmette segnali IR in modalità portante o a impulsi a bassa frequenza, con uscita a burst o continua.

![Screenshot di FlipIRFreq su Flipper Zero](/pack/screens/flipirfreq.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Percorso SD** | `/ext/apps/Infrared/flipirfreq.fap` |
| **Autore** | jsammarco |
| **Versione** | `0.2` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/jsammarco/FlipIRFreq" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Infrared → FlipIRFreq` e imposta `Signal Type` su `CARR` (`10 kHz`–`1 MHz`) o `PULSE` (`10.0 Hz`–`500.0 Hz`).
- Regola `Frequency` con `Left`/`Right` (`CARR`: pressione breve ±`100 Hz`, prolungata ±`1 kHz`; `PULSE`: breve ±`0.1 Hz`, prolungata ±`1.0 Hz`), `Duty Cycle` (`1%`–`99%`) e `Burst Time` (`1 ms`–`5000 ms` in `BURST` vs `CONT`).
- Seleziona `IR Output` (`AUTO`, `INT` o `EXT` su GPIO `PA7` pin 2) e attiva `Transmit` (diventa `STOP` durante la trasmissione).
- Le impostazioni vengono salvate tra gli avvii in `/ext/apps_data/flipirfreq/flipirfreq.settings`.

## Note del pacchetto

Invia IR in modalità portante o impulsi a bassa frequenza con frequenza, duty cycle e modalità di uscita regolabili.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/jsammarco/FlipIRFreq)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
