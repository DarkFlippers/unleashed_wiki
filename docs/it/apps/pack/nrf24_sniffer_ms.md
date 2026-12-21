---
title: "Sniffer MS"
description: "Sniffa pacchetti di tastiere e mouse wireless a 2,4 GHz utilizzando un modulo radio esterno nRF24L01+."
pack: extra
category: "GPIO"
appid: "nrf24_sniffer_ms"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrfsniff_ms"]
---
# Sniffer MS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_sniffer_ms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Sniffa pacchetti di tastiere e mouse wireless a 2,4 GHz utilizzando un modulo radio esterno nRF24L01+.

![Screenshot di Sniffer MS su Flipper Zero](/pack/screens/nrf24_sniffer_ms.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `NRF24` |
| **Percorso SD** | `/ext/apps/GPIO/NRF24/nrf24_sniffer_ms.fap` |
| **Autore** | bolknote |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/hangman) |

## Come usarla

- Collega un modulo nRF24L01+ alla SPI di Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) e a `B2` (pin 6).
- Apri `Apps → GPIO → NRF24 → Sniffer MS` per catturare pacchetti di tastiere e mouse wireless a 2.4 GHz.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrfsniff_ms)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
