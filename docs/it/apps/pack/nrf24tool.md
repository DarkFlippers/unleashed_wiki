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

![Screenshot di NRF24 Tool su Flipper Zero](/pack/screens/nrf24tool.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/OuinOuin74/nrf24tool" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo nRF24L01+ alla SPI di Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) e `B2` (pin 6), poi apri `Apps → GPIO → NRF24 → NRF24 Tool`.
- Usa `Emission` (TX) per inviare pacchetti personalizzati in hex, ASCII o in batch da file di testo con logging, e `Reception` (RX) per catturare pacchetti (`OK` alterna vista hex/ASCII).
- Usa `Sniffer` per rilevare e salvare passivamente indirizzi di ricevitori Unifying, poi esegui `Bad Mouse` per iniettare script tastiera.
- Elenchi indirizzi, impostazioni e log RX/TX vengono salvati in `/ext/apps_data/nrf24tool/`; `Bad Mouse` usa script `.txt` e layout `.kl` da `/ext/badusb`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/OuinOuin74/nrf24tool)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24tool)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
