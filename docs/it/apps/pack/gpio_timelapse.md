---
title: "[GPIO] Timelapse"
description: "Intervallometro e controller di scatto remoto per fotocamere collegate ai GPIO di Flipper Zero."
pack: extra
category: "GPIO"
appid: "gpio_timelapse"
lastUpdated: false
original: ["https://github.com/theageoflove/flipperzero-zeitraffer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse"]
---
# [GPIO] Timelapse

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_timelapse.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Intervallometro e controller di scatto remoto per fotocamere collegate ai GPIO di Flipper Zero.

![Screenshot di [GPIO] Timelapse su Flipper Zero](/pack/screens/gpio_timelapse.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/gpio_timelapse.fap` |
| **Autore** | Aurelius Rosenbaum |
| **Versione** | `1.2` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/gpio_timelapse) |

## Come usarla

- Collega uno scatto remoto a 3 pin per fotocamera (tramite fotoaccoppiatori come EL817C) ai GPIO di Flipper, poi apri `Apps → GPIO → [GPIO] Timelapse`.
- Imposta l'intervallo con `Up`/`Down` e il numero di scatti con `Left`/`Right` (`0` infinito, `-1` `BULB`; tieni premute le frecce per salti di ±10).
- Premi `OK` per avviare/mettere in pausa (ritardo di 3 secondi), tieni premuto `OK` per la retroilluminazione, `Back` per azzerare e tieni premuto `Back` per uscire.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/theageoflove/flipperzero-zeitraffer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/timelapse)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/gpio_timelapse)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
