---
title: "SPI Mem Manager"
description: "Applicazione per leggere e scrivere chip di memoria SPI serie 25."
pack: base
category: "GPIO"
appid: "spi_mem_manager"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager"]
---
# SPI Mem Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spi_mem_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Applicazione per leggere e scrivere chip di memoria SPI serie 25.

![Screenshot di SPI Mem Manager su Flipper Zero](/pack/screens/spi_mem_manager.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `Programmers` |
| **Percorso SD** | `/ext/apps/GPIO/Programmers/spi_mem_manager.fap` |
| **Versione** | `1.5` |
| **Catalogo ufficiale** | [Ufficiale (OFW)](https://lab.flipper.net/apps/spi_mem_manager) |

## Come usarla

- Apri `Apps → GPIO → Programmers → SPI Mem Manager` e controlla `Wiring` per collegare una memoria flash serie 25 via SPI (`A7`/`A6`/`B3`/`A4`).
- Esegui `Read` per salvare dump `.bin` in `/ext/spimem`, oppure seleziona `Erase` per cancellare il chip.
- Apri `Saved` per usare `Write`, `Compare`, visualizzare `Info` o fare `Delete` sui file `.bin` salvati.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/spi_mem_manager)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
