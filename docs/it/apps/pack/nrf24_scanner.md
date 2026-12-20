---
title: "NRF24 Scanner"
description: "Scansiona i canali 2,4 GHz con nRF24L01+ per scoprire dispositivi wireless attivi e registrarne gli indirizzi."
pack: extra
category: "GPIO"
appid: "nrf24_scanner"
lastUpdated: false
original: ["https://github.com/vad7/nrf24scan", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan"]
---
# NRF24 Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Scansiona i canali 2,4 GHz con nRF24L01+ per scoprire dispositivi wireless attivi e registrarne gli indirizzi.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `NRF24` |
| **Percorso SD** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Autore** | vad7 |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un modulo radio nRF24L01+ alla SPI di Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (pin 6) e 5V (pin 1) se necessario.
- Apri `Apps → GPIO → NRF24 → NRF24 Scanner` per scansionare i canali a 2.4 GHz alla ricerca di trasmettitori nRF24 attivi.
- Gli indirizzi rilevati vengono salvati come file `.txt` in `/ext/nrf24scan`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/vad7/nrf24scan)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
