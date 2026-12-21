---
title: "TagTinker"
description: "Strumento didattico per lo studio di etichette elettroniche da scaffale (ESL) di propria proprietà."
pack: extra
category: "Infrared"
appid: "tagtinker"
lastUpdated: false
original: ["https://github.com/i12bp8/TagTinker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker"]
---
# TagTinker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tagtinker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Infrarossi</span>
</div>

Strumento didattico per lo studio di etichette elettroniche da scaffale (ESL) di propria proprietà.

![Screenshot di TagTinker su Flipper Zero](/pack/screens/tagtinker.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Percorso SD** | `/ext/apps/Infrared/tagtinker.fap` |
| **Autore** | i12bp8 |
| **Versione** | `2.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/i12bp8/TagTinker" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Infrared → TagTinker` per inviare comandi IR (`Change Page`, `Diagnostic Page`) o immagini `.bmp` con dithering (tramite il preparatore web) a etichette ESL IR di tua proprietà.
- Imposta `Page`, `Duration`/`Forever` e `Repeats`, poi scegli `>> Transmit <<`; configura `Width`, `Height` e `Color` (`>> Save <<`, salvati in `/ext/apps_data/tagtinker`).
- Funzionano solo le ESL a infrarossi corrispondenti alle cifre 13–16 del codice a barre a 17 caratteri (i tag RF 2.4 GHz come VUSION/Hanshow non sono supportati; `+ Scan NFC` non distingue IR da RF).
- Attenzione: molte ESL IR conservano firmware e indirizzo in RAM volatile — rimuovere o scaricare la batteria può cancellare definitivamente il tag.
- Opzionalmente collega un modulo companion UART su `TX` (`pin 13`) / `RX` (`pin 14`).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/i12bp8/TagTinker)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/TagTinker)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
