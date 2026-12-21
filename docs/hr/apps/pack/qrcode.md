---
title: "QR Code"
description: "Generirajte i prikažite QR kodove na zaslonu Flipper Zero iz spremljenih tekstualnih datoteka na SD kartici."
pack: extra
category: "Tools"
appid: "qrcode"
lastUpdated: false
original: ["https://github.com/bmatcuk/flipperzero-qrcode", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode"]
---
# QR Code

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/qrcode.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Alati</span>
</div>

Generirajte i prikažite QR kodove na zaslonu Flipper Zero iz spremljenih tekstualnih datoteka na SD kartici.

![Snimka zaslona aplikacije QR Code na Flipper Zero](/pack/screens/qrcode.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Alati |
| **Putanja na SD kartici** | `/ext/apps/Tools/qrcode.fap` |
| **Autor** | Bob Matcuk |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/qrcode) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/bmatcuk/flipperzero-qrcode" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Izradite tekstualne `.qrcode` datoteke u `/ext/qrcodes` pomoću zaglavlja `Filetype: QRCode`, `Version: 0` (brže) i `Message: <text>`.
- Za višelinijski tekst ili ručno kodiranje koristite `Version: 1` s više redaka `Message:` te opcijskim poljima `QRMode` (`N` numerički itd.), `QRVersion` i `QRECC` tim redoslijedom (automatski se biraju ako izostanu).
- Otvorite `Apps → Tools → QR Code` i odaberite `.qrcode` datoteku za prikaz na zaslonu.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/bmatcuk/flipperzero-qrcode)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperzero-qrcode)
- [Flipper Lab katalog](https://lab.flipper.net/apps/qrcode)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
