---
title: "Channel Scanner"
description: "Scansiona la banda 2,4 GHz per rilevare l'utilizzo dei canali."
pack: extra
category: "GPIO"
appid: "nrf24channelscanner"
lastUpdated: false
original: ["https://github.com/htotoo/NRF24ChannelScanner", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner"]
---
# Channel Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24channelscanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Scansiona la banda 2,4 GHz per rilevare l'utilizzo dei canali.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `NRF24` |
| **Percorso SD** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Autore** | htotoo |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/nrf24channelscanner) |

## Come usarla

- Collega un modulo nRF24L01+ alla SPI di Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS), `B2` (pin 6) e 5V (pin 1) se necessario.
- Apri `Apps → GPIO → NRF24 → Channel Scanner` per visualizzare in tempo reale l'occupazione dei canali a 2.4 GHz sullo spettro.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/htotoo/NRF24ChannelScanner)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
