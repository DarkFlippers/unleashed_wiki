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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/DarkFlippers/super-sniffer-card" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → Sniffer Card` i odaberite `Set Sniffer UID` za učitavanje ciljnog UID-a s oznake, spremljenog `.nfc` dumpa ili ručnim unosom.
- Prislonite odgovarajuću 4-bajtnu ili 7-bajtnu Super Sniffer karticu na Flipper za upis i provjeru UID-a (svaka kartica prihvaća samo svoju fizičku duljinu UID-a).
- Prislonite sniffer karticu na ciljni MIFARE Classic čitač najmanje dvaput po sektoru kako biste uhvatili autentifikacijske nonce vrijednosti.
- Pokrenite `Read Sniffer Card` za pregled uhvaćenih sektora, vrsta ključeva i nonceova te ih spremite u `/ext/nfc/.mfkey32.log` za MFKey.

## Napomene paketa

Čita MIFARE Classic provjere autentičnosti koje je Super Sniffer kartica uhvatila s čitača, prosljeđuje ih aplikaciji MFKey kao nonce vrijednosti i omogućuje postavljanje UID-a kartice.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/DarkFlippers/super-sniffer-card)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/super-sniffer-card)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
