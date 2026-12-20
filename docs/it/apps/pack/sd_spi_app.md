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

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/sd_spi_app.fap` |
| **Autore** | Gl1tchub |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un breakout esterno per scheda SD alla SPI di Flipper (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS).
- Apri `Apps → GPIO → SD SPI` ed esegui `SD Init` o `SD Status` per controllare la scheda collegata.
- Configura `Password` ed esegui `SD Lock`, `SD Unlock` o `SD Force Erase`; i dati dell'app vengono salvati in `/ext/apps_data/sdspi`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/Gl1tchub/Flipperzero-SD-SPI)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/sd_spi)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
