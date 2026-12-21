---
title: "Passport Reader"
description: "Legge passaporti elettronici e documenti di viaggio eMRTD via NFC tramite autenticazione BAC."
pack: extra
category: "NFC"
appid: "passy"
lastUpdated: false
original: ["https://github.com/bettse/passy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy"]
---
# Passport Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/passy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Legge passaporti elettronici e documenti di viaggio eMRTD via NFC tramite autenticazione BAC.

![Screenshot di Passport Reader su Flipper Zero](/pack/screens/passy.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/passy.fap` |
| **Autore** | bettse |
| **Versione** | `1.6` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/passy) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/bettse/passy" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → Passport Reader` e inserisci le credenziali MRZ BAC del passaporto: numero di passaporto, data di nascita e data di scadenza.
- Appoggia il retro di Flipper Zero ben piatto sul chip NFC dell'ePassport / eMRTD per autenticarti e leggerne i dati.
- Attiva la modalità `Debug` di Flipper per sbloccare il menu nascosto `Advanced` e ispezionare altri Data Group (DG).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/bettse/passy)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/passy)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
