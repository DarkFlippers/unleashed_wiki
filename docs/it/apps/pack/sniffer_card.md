---
title: "Sniffer Card"
description: "Legge le tracce di autenticazione MIFARE Classic raccolte da una scheda Super Sniffer su un lettore e le salva come nonce MFKey32 per recuperare le chiavi con l'app MFKey."
pack: base
category: "NFC"
appid: "sniffer_card"
lastUpdated: false
original: ["https://github.com/DarkFlippers/super-sniffer-card", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card"]
---
# Sniffer Card

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sniffer_card.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Legge le tracce di autenticazione MIFARE Classic raccolte da una scheda Super Sniffer su un lettore e le salva come nonce MFKey32 per recuperare le chiavi con l'app MFKey.

![Screenshot di Sniffer Card su Flipper Zero](/pack/screens/sniffer_card.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | NFC |
| **Percorso SD** | `/ext/apps/NFC/sniffer_card.fap` |
| **Autore** | mishamyte |
| **Versione** | `0.2` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/DarkFlippers/super-sniffer-card" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → NFC → Sniffer Card` e scegli `Set Sniffer UID` per caricare l'UID target da un tag, da un dump `.nfc` salvato o con inserimento manuale.
- Appoggia una carta Super Sniffer da 4 o 7 byte corrispondente a Flipper per scrivere e verificare l'UID (ogni carta accetta solo la propria lunghezza UID fisica).
- Avvicina la sniffer card al lettore MIFARE Classic target almeno due volte per settore per catturare i nonce di autenticazione.
- Esegui `Read Sniffer Card` per ispezionare settori catturati, tipi di chiave e nonce, e salvali in `/ext/nfc/.mfkey32.log` per MFKey.

## Note del pacchetto

Legge le autenticazioni MIFARE Classic catturate da una scheda Super Sniffer su un lettore, le passa a MFKey come nonce e imposta l'UID della scheda.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/DarkFlippers/super-sniffer-card)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
