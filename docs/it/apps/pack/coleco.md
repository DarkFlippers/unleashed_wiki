---
title: "RC2014 ColecoVision"
description: "Interfaccia con un retrocomputer RC2014 ColecoVision tramite l'header GPIO di Flipper Zero."
pack: extra
category: "GPIO"
appid: "coleco"
lastUpdated: false
original: ["https://github.com/ezod/flipperzero-rc2014-coleco", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco"]
---
# RC2014 ColecoVision

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coleco.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Interfaccia con un retrocomputer RC2014 ColecoVision tramite l'header GPIO di Flipper Zero.

![Screenshot di RC2014 ColecoVision su Flipper Zero](/pack/screens/coleco.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/coleco.fap` |
| **Autore** | ezod |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/ezod/flipperzero-rc2014-coleco" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Richiede un RC2014 dotato di scheda video `TMS9918A`, scheda audio `SN76489`, modulo porta controller ColecoVision per RC2014 (8 linee dati + selezione modalità) e scheda di multiplexing GPIO per Flipper.
- Collega l'interfaccia di multiplexing GPIO al connettore GPIO di Flipper Zero (usa pin GPIO configurabili e `5V` sul pin 1); i moduli ROM paginabili di serie devono essere modificati per gli indirizzi di porta ColecoVision.
- Apri `Apps → GPIO → RC2014 ColecoVision` per usare Flipper Zero come controller di gioco ColecoVision per l'RC2014.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/ezod/flipperzero-rc2014-coleco)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/rc2014_coleco)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
