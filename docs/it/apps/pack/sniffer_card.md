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

- Apri `Apps → NFC → Sniffer Card`, scegli `Set Sniffer UID` e copia un UID target da 4 o 7 byte (da tag, dump `.nfc` o inserimento manuale) su una scheda Super Sniffer compatibile.
- Avvicina la sniffer card al lettore target almeno due volte per settore per catturare le tracce di autenticazione MIFARE Classic.
- Seleziona `Read Sniffer Card` per scrivere i nonce in `/ext/nfc/.mfkey32.log` e recuperare le chiavi con l'app MFKey.

## Note del pacchetto

Legge le autenticazioni MIFARE Classic catturate da una scheda Super Sniffer su un lettore, le passa a MFKey come nonce e imposta l'UID della scheda.

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/DarkFlippers/super-sniffer-card)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
