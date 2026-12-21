---
title: "[SPI] Terminal"
description: "Applicazione terminale per l'interfaccia SPI."
pack: extra
category: "GPIO"
appid: "flipper_spi_terminal"
lastUpdated: false
original: ["https://github.com/janwiesemann/flipper-spi-terminal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal"]
---
# [SPI] Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_spi_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Applicazione terminale per l'interfaccia SPI.

![Screenshot di [SPI] Terminal su Flipper Zero](/pack/screens/flipper_spi_terminal.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/flipper_spi_terminal.fap` |
| **Autore** | Jan Wiesemann |
| **Versione** | `0.4` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/flipper_spi_terminal) |

## Come usarla

- Collega il dispositivo target SPI ai GPIO di Flipper: `A7` (MOSI), `A6` (MISO), `B3` (SCK) e `A4` (CS).
- Apri `Apps → GPIO → [SPI] Terminal` per inviare e ispezionare il traffico SPI; premi `OK` per visualizzare l'aiuto sullo schermo.
- Le ultime impostazioni usate del terminale vengono salvate automaticamente in `/ext/apps_data/flipper_spi_terminal`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/janwiesemann/flipper-spi-terminal)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipper_spi_terminal)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
