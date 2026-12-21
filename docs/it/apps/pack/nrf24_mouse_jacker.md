---
title: "[NRF24] Mouse Jacker"
description: "App che lavora insieme a NRF24 Sniffer per eseguire attacchi MouseJack."
pack: base
category: "GPIO"
appid: "nrf24_mouse_jacker"
lastUpdated: false
original: ["https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker"]
---
# [NRF24] Mouse Jacker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

App che lavora insieme a NRF24 Sniffer per eseguire attacchi MouseJack.

![Screenshot di [NRF24] Mouse Jacker su Flipper Zero](/pack/screens/nrf24_mouse_jacker.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `NRF24` |
| **Percorso SD** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker.fap` |
| **Autore** | @mothball187 & @xMasterX |
| **Versione** | `1.2` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un modulo NRF24 via SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) più `B2` (pin 6) e alimentazione.
- Cattura prima gli indirizzi di destinazione con `[NRF24] Sniffer` in `/ext/apps_data/nrf24_sniffer/addresses.txt`.
- Apri `Apps → GPIO → NRF24 → [NRF24] Mouse Jacker`, scegli un indirizzo target e seleziona un payload `.txt` da `/ext/badusb`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/mothball187/flipperzero-nrf24/tree/main/mousejacker)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mousejacker)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
