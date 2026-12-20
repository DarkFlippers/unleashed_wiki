---
title: "Sniffer Card"
description: "Čita tragove MIFARE Classic provjere autentičnosti koje je kartica Super Sniffer prikupila s čitača i sprema ih kao MFKey32 nonce vrijednosti za oporavak ključeva u aplikaciji MFKey."
pack: base
category: "NFC"
appid: "sniffer_card"
lastUpdated: false
original: ["https://github.com/DarkFlippers/super-sniffer-card", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card"]
---
# Sniffer Card

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sniffer_card.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Čita tragove MIFARE Classic provjere autentičnosti koje je kartica Super Sniffer prikupila s čitača i sprema ih kao MFKey32 nonce vrijednosti za oporavak ključeva u aplikaciji MFKey.

![Snimka zaslona aplikacije Sniffer Card na Flipper Zero](/pack/screens/sniffer_card.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/sniffer_card.fap` |
| **Autor** | mishamyte |
| **Verzija** | `0.2` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Otvorite `Apps → NFC → Sniffer Card`, odaberite `Set Sniffer UID` i kopirajte ciljni 4- ili 7-bajtni UID (s oznake, iz `.nfc` dumpa ili ručnim unosom) na odgovarajuću Super Sniffer karticu.
- Prislonite sniffer karticu na ciljni čitač najmanje dvaput po sektoru za snimanje tragova MIFARE Classic autentifikacije.
- Odaberite `Read Sniffer Card` kako biste zapisali nonce vrijednosti u `/ext/nfc/.mfkey32.log` za oporavak ključeva aplikacijom MFKey.

## Napomene paketa

Čita MIFARE Classic provjere autentičnosti koje je Super Sniffer kartica uhvatila s čitača, prosljeđuje ih aplikaciji MFKey kao nonce vrijednosti i omogućuje postavljanje UID-a kartice.

## Kako preuzeti

Predinstalirano u zadanoj Unleashed inačici i e inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/DarkFlippers/super-sniffer-card)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
