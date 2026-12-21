---
title: "[NRF24] Sniffer"
description: "App che cattura indirizzi da usare con NRF24 Mouse Jacker per eseguire attacchi MouseJack."
pack: base
category: "GPIO"
appid: "nrf24_sniffer"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff"]
---
# [NRF24] Sniffer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

App che cattura indirizzi da usare con NRF24 Mouse Jacker per eseguire attacchi MouseJack.

![Screenshot di [NRF24] Sniffer su Flipper Zero](/pack/screens/nrf24_sniffer.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `NRF24` |
| **Percorso SD** | `/ext/apps/GPIO/NRF24/nrf24_sniffer.fap` |
| **Autore** | @mothball187 & @xMasterX |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un modulo NRF24 via SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) più `B2` (pin 6) e alimentazione.
- Apri `Apps → GPIO → NRF24 → [NRF24] Sniffer` per catturare gli indirizzi delle periferiche wireless vicine destinati a `[NRF24] Mouse Jacker`.
- Controlla `/ext/nrfsniff` sulla scheda SD per i dati catturati dall'app.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/gpio/nrf24)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nrfsniff)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
