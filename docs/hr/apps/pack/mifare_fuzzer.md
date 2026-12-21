---
title: "Mifare Fuzzer"
description: "Emulira MIFARE Classic kartice s raznim UID-ovima radi provjere reakcije čitača."
pack: extra
category: "NFC"
appid: "mifare_fuzzer"
lastUpdated: false
original: ["https://github.com/spheeere98/mifare_fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer"]
---
# Mifare Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mifare_fuzzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Emulira MIFARE Classic kartice s raznim UID-ovima radi provjere reakcije čitača.

![Snimka zaslona aplikacije Mifare Fuzzer na Flipper Zero](/pack/screens/mifare_fuzzer.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Podmapa** | `MIFARE` |
| **Putanja na SD kartici** | `/ext/apps/NFC/MIFARE/mifare_fuzzer.fap` |
| **Autor** | @spheeere98 @Sil333033 |
| **Verzija** | `1.5` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/mifare_fuzzer) |

## Kako koristiti

- Otvorite `Apps → NFC → MIFARE → Mifare Fuzzer` i odaberite `Classic 1k`, `Classic 4k`, `Ultralight` ili `From file` (`.nfc` u `/ext/nfc`).
- Izaberite `Test Values`, `Random Values` ili `Load UIDs from file` (`.txt` popisi u `/ext/mifare_fuzzer`).
- Prislonite Flipper na čitač za izmjenu emuliranih UID-ova i provjeru kako čitač reagira.

## Napomene paketa

Ispravljeno rušenje pri izlasku. / Ažuriranje: prilagođeno novom NFC API-ju autora @Sil333033.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/spheeere98/mifare_fuzzer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer)
- [Flipper Lab katalog](https://lab.flipper.net/apps/mifare_fuzzer)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
