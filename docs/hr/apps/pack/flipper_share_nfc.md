---
title: "Flipper Share NFC"
description: "Izravan prijenos datoteka između Flipper uređaja putem NFC-a."
pack: base
category: "NFC"
appid: "flipper_share_nfc"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc"]
---
# Flipper Share NFC

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_nfc.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Izravan prijenos datoteka između Flipper uređaja putem NFC-a.

![Snimka zaslona aplikacije Flipper Share NFC na Flipper Zero](/pack/screens/flipper_share_nfc.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/flipper_share_nfc.fap` |
| **Autor** | @lomalkin |
| **Verzija** | `1.5` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/flipper_share_nfc) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Na Flipperu koji prima otvorite `Apps → NFC → Flipper Share NFC` i odaberite `Receive via NFC`; na pošiljatelju odaberite `Send via NFC`, izaberite datoteku i pritisnite `OK`.
- Držite NFC antene (gornji/stražnji rub) oba Flippera u dodiru; prijenos radi brzinom ~7 KB/s putem ISO14443-3A (najbrži prijenos u Flipper Shareu).
- Prekinuti prijenosi automatski se nastavljaju čim se antene ponovno dotaknu; MD5-provjerene datoteke spremaju se u `/ext/inbox/`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_nfc)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_nfc)
- [Flipper Lab katalog](https://lab.flipper.net/apps/flipper_share_nfc)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
