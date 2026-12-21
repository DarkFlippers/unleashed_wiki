---
title: "Barcode App"
description: "Permette di visualizzare diversi tipi di codici a barre sullo schermo di Flipper Zero."
pack: base
category: "Tools"
appid: "barcode_app"
lastUpdated: false
original: ["https://github.com/Kingal1337/flipper-barcode-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen"]
---
# Barcode App

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/barcode_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Strumenti</span>
</div>

Permette di visualizzare diversi tipi di codici a barre sullo schermo di Flipper Zero.

![Screenshot di Barcode App su Flipper Zero](/pack/screens/barcode_app.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Strumenti |
| **Percorso SD** | `/ext/apps/Tools/barcode_app.fap` |
| **Autore** | @Kingal1337, AzureSky |
| **Versione** | `2.1` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/barcode_app) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Kingal1337/flipper-barcode-generator" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → Barcode App` e scegli `Create Barcode` (`Left`/`Right` seleziona il formato), `Load Barcode` o `Edit Barcode` (scorri fino in fondo al modulo di modifica per eliminare).
- Supporta `UPC-A` (11/12 cifre), `EAN-8` (7/8), `EAN-13` (12/13), `Code 39`, `Codabar`, `Code 128` (Set B), `Code 128C` e `QR Code` Versione 1 (fino a 41 cifre, 25 alfanumerici o 17 caratteri ASCII).
- Le tastiere limitano i tasti ai caratteri validi per il formato; UPC/EAN calcolano automaticamente la cifra di controllo con la lunghezza ridotta, Code 128C esegue il padding dei conteggi dispari e spazi/trattini sono ignorati.
- I file `.txt` salvati si trovano in `/ext/apps_data/barcodes`; consulta `Error Codes Info` se la validazione fallisce.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/apps/barcode)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Kingal1337/flipper-barcode-generator)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/barcode_gen)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/barcode_app)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
