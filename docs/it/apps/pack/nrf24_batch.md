---
title: "NRF24 Batch"
description: "Esegue in batch comandi di scansione, sniffing e iniezione nRF24L01+ da script salvati sulla scheda SD."
pack: extra
category: "GPIO"
appid: "nrf24_batch"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch"]
---
# NRF24 Batch

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_batch.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Esegue in batch comandi di scansione, sniffing e iniezione nRF24L01+ da script salvati sulla scheda SD.

![Screenshot di NRF24 Batch su Flipper Zero](/pack/screens/nrf24_batch.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `NRF24` |
| **Percorso SD** | `/ext/apps/GPIO/NRF24/nrf24_batch.fap` |
| **Autore** | bolknote |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/hangman) |

## Come usarla

- Collega un modulo nRF24L01+ alla SPI di Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (pin 6) e 5V (pin 1) se necessario.
- Posiziona gli script batch di comandi `.txt` all'interno di `/ext/nrf24batch`.
- Apri `Apps → GPIO → NRF24 → NRF24 Batch` e seleziona uno script per eseguire automaticamente scansioni, sniffing o injection.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24-batch)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
