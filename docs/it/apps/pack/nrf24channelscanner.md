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

![Screenshot di Channel Scanner su Flipper Zero](/pack/screens/nrf24channelscanner.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `NRF24` |
| **Percorso SD** | `/ext/apps/GPIO/NRF24/nrf24channelscanner.fap` |
| **Autore** | htotoo |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/nrf24channelscanner) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/htotoo/NRF24ChannelScanner" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo nRF24L01+: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (IRQ scollegato; aggiungi un condensatore da 3.3–10 µF tra VCC/GND se instabile).
- Apri `Apps → GPIO → NRF24 → Channel Scanner`, premi brevemente `OK` per avviare/fermare una scansione o tieni premuto `OK` per una scansione continua fino all'arresto.
- A scansione ferma premi `Left`/`Right` per ispezionare le frequenze dei canali (breve avanza di 1, prolungata di 10); usa `Up`/`Down` per cambiare il tempo di permanenza sul canale (consigliato `150 us`).
- Tieni premuto `Back` per uscire.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/htotoo/NRF24ChannelScanner)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24channelscanner)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/nrf24channelscanner)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
