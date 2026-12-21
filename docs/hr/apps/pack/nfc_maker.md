---
title: "NFC Maker"
description: "Izrađujte NFC datoteke za Bluetooth MAC adrese, kontakte, poveznice, e-poštu, telefonske brojeve, tekst i Wi-Fi mreže."
pack: base
category: "NFC"
appid: "nfc_maker"
lastUpdated: false
original: ["https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker"]
---
# NFC Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Izrađujte NFC datoteke za Bluetooth MAC adrese, kontakte, poveznice, e-poštu, telefonske brojeve, tekst i Wi-Fi mreže.

![Snimka zaslona aplikacije NFC Maker na Flipper Zero](/pack/screens/nfc_maker.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/nfc_maker.fap` |
| **Autor** | @WillyJL |
| **Verzija** | `2.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → NFC Maker` i odaberite NDEF predložak (`HTTPS Link`, `Plain URL`, `WiFi Login`, `Contact Vcard`, `Bluetooth MAC`, `Mail Address`, `Text Note` ili `Empty`).
- Odaberite ciljni tip oznake: `NTAG 203/213/215/216`, `NTAG I2C 1K/2K`, `MIFARE Classic 0.3K/1K/4K` ili `SLIX`/`SLIX-S`/`SLIX-L`/`SLIX2`.
- Ispunite polja (`Open`, `WPA 2 Personal` ili `WPA 2 Enterprise` za Wi-Fi) i spremite generiranu `.nfc` datoteku u `/ext/nfc`.
- Emulirajte ili zapišite spremljenu datoteku iz `NFC → Saved`; napomena: iOS/iPhone uređaji ne podržavaju neke NDEF tipove poput `Contact Vcard` i `WiFi Login`.

## Napomene paketa

izrada oznaka s URL-ovima, Wi-Fi podacima i drugim sadržajem.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Next-Flip/Momentum-Apps/tree/dev/nfc_maker)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_maker)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
