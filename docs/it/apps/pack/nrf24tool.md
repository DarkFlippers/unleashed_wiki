---
title: "NRF24 Tool"
description: "App di utilità per nRF24L01."
pack: extra
category: "GPIO"
appid: "nrf24tool"
lastUpdated: false
original: ["https://github.com/OuinOuin74/nrf24tool", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool"]
---
# NRF24 Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24tool.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

App di utilità per nRF24L01.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `NRF24` |
| **Percorso SD** | `/ext/apps/GPIO/NRF24/nrf24tool.fap` |
| **Autore** | S. Terrier |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un modulo nRF24L01+ alla SPI di Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) e a `B2` (pin 6).
- Apri `Apps → GPIO → NRF24 → NRF24 Tool` e scegli `Reception`, `Emission`, `Sniffer` o `Bad Mouse`.
- Liste indirizzi, impostazioni e log RX/TX si trovano in `/ext/apps_data/nrf24tool/`; `Bad Mouse` usa script `.txt` e layout `.kl` da `/ext/badusb`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/OuinOuin74/nrf24tool)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
