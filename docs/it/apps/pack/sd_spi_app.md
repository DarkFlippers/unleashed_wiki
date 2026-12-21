---
title: "SD SPI"
description: "Gestione del blocco SPI per schede SD."
pack: extra
category: "GPIO"
appid: "sd_spi_app"
lastUpdated: false
original: ["https://github.com/Gl1tchub/Flipperzero-SD-SPI", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi"]
---
# SD SPI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sd_spi_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Gestione del blocco SPI per schede SD.

![Screenshot di SD SPI su Flipper Zero](/pack/screens/sd_spi_app.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Autore** | Gl1tchub |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Gl1tchub/Flipperzero-SD-SPI" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un breakout SD esterno alla SPI di Flipper: `9/3.3V`→`+3.3V`, `8/GND`→`GND`, `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CS, `5/B3`→SCK.
- Apri `Apps → GPIO → SD SPI` ed esegui `SD Init` ogni volta che inserisci una scheda; verifica che `R1` mostri `NO ERROR` in `SD Status` prima di eseguire comandi CMD42.
- Imposta `Password` ed esegui `SD Lock` o `SD Unlock`; `SD Force Erase` rimuove una password sconosciuta ma cancella permanentemente tutti i dati sulla scheda.
- Dopo il primo salvataggio la password viene memorizzata in `/ext/apps_data/sdspi/pwd.txt`, modificabile esternamente per usare caratteri non disponibili sulla tastiera di Flipper.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
