---
title: "Varta"
description: "Applicazione per lavorare con chiavi e lettori Varta-M."
pack: base
category: "RFID"
appid: "varta"
lastUpdated: false
original: ["https://github.com/DarkFlippers/varta", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta"]
---
# Varta

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/varta.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Applicazione per lavorare con chiavi e lettori Varta-M.

![Screenshot di Varta su Flipper Zero](/pack/screens/varta.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | RFID |
| **Percorso SD** | `/ext/apps/RFID/varta.fap` |
| **Autore** | mishamyte |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/DarkFlippers/varta" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → RFID → Varta` e seleziona `Read` con un portachiavi Varta-M (`АКД-2020М`) sul retro di Flipper per verificarne ID e marcatore anti-copia nascosto.
- La lettura riporta `Genuine key`, `Unprotected clone` (semplice copia EM4100 che non apre le porte), `Not a Varta key` o `Not an EM4100`.
- Usa `Add Manually` per ricostruire una chiave completamente funzionante usando solo il numero ID stampato sul portachiavi.
- Esegui `Emulate` per aprire citofoni compatibili, `Info` per ispezionare i campi o `Save T5577 Dump` per scrivere un dump `.rfid` in `/ext/lfrfid`.

## Note del pacchetto

Legge, identifica ed emula chiavi citofoniche Варта-М (Varta-M), ricostruisce una chiave funzionante dal numero stampato sul portachiavi e verifica cosa richiede un lettore.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/DarkFlippers/varta)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
