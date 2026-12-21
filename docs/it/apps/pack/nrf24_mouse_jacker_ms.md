---
title: "Mouse Jacker MS"
description: "Applicazione Mouse Jacker MS per Flipper Zero (GPIO)."
pack: extra
category: "GPIO"
appid: "nrf24_mouse_jacker_ms"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mousejacker_ms"]
---
# Mouse Jacker MS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker_ms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Applicazione Mouse Jacker MS per Flipper Zero (GPIO).

![Screenshot di Mouse Jacker MS su Flipper Zero](/pack/screens/nrf24_mouse_jacker_ms.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `NRF24` |
| **Percorso SD** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker_ms.fap` |
| **Autore** | bolknote |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/hangman) |

## Come usarla

- Collega un modulo nRF24L01+ alla SPI di Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) e a `B2` (pin 6).
- Posiziona gli script `.txt` o i file target in `/ext/mousejacker` (o i log di sniffing in `/ext/apps_data/nrf24_sniffer_ms`).
- Apri `Apps → GPIO → NRF24 → Mouse Jacker MS` per scegliere un target ed eseguire i payload.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mousejacker_ms)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
