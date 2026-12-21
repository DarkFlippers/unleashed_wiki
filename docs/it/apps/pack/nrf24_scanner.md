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

![Screenshot di NRF24 Scanner su Flipper Zero](/pack/screens/nrf24_scanner.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `NRF24` |
| **Percorso SD** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Autore** | vad7 |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/vad7/nrf24scan" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo nRF24L01+ ai GPIO di Flipper: `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (lascia IRQ scollegato; aggiungi un condensatore da 3.3–10 µF tra VCC/GND se instabile).
- Apri `Apps → GPIO → NRF24 → NRF24 Scanner`: parte in modalità `sniff` cercando pacchetti Enhanced ShockBurst validi o grezzi (payload RAW max 23 byte).
- Usa `Up`/`Down` per navigare i menu, `Left`/`Right` per regolare impostazioni (CRC 1/2 byte, ESB, payload minimo) o vista elenco, `OK` breve per scegliere modalità e `OK` lungo per azioni secondarie.
- Gli indirizzi rilevati e i log vengono salvati come file `.txt` in `/ext/nrf24scan` e possono essere ritrasmessi.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/vad7/nrf24scan)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
