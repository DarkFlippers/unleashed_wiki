---
title: "NFC Magic"
description: "Aplikacija za pisanje na NFC oznake s promjenjivim sektorom 0."
pack: base
category: "NFC"
appid: "nfc_magic"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic"]
---
# NFC Magic

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_magic.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Aplikacija za pisanje na NFC oznake s promjenjivim sektorom 0.

![Snimka zaslona aplikacije NFC Magic na Flipper Zero](/pack/screens/nfc_magic.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | NFC |
| **Podmapa** | `MIFARE` |
| **Putanja na SD kartici** | `/ext/apps/NFC/MIFARE/nfc_magic.fap` |
| **Verzija** | `2.4` |
| **Službeni katalog** | [Službeni (OFW)](https://lab.flipper.net/apps/nfc_magic) |

## Kako koristiti

- Otvorite `Apps → NFC → MIFARE → NFC Magic` i prislonite magic oznaku (s upisivim sektorom 0) uz Flipper kako biste je prepoznali.
- Koristite `Write` (s `.nfc` datotekom), `Write UID`, `Dump` ili `Wipe` za programiranje ili brisanje oznake.
- Prema potrebi pokrenite opcije specifične za čip poput `Auth With Password`, `Change password`, `Set Shadow Mode` i prekidača za Direct Write Mode.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nfc_magic)
- [Flipper Lab katalog](https://lab.flipper.net/apps/nfc_magic)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
