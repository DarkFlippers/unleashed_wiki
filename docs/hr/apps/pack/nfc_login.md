---
title: "NFC Login"
description: "Prijava na računalo pomoću NFC-a putem USB HID ili BLE HID sučelja."
pack: extra
category: "NFC"
appid: "nfc_login"
lastUpdated: false
original: ["https://github.com/Play2BReal/NFC-Login", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login"]
---
# NFC Login

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_login.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Prijava na računalo pomoću NFC-a putem USB HID ili BLE HID sučelja.

![Snimka zaslona aplikacije NFC Login na Flipper Zero](/pack/screens/nfc_login.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/nfc_login.fap` |
| **Autor** | Play2BReal |
| **Verzija** | `1.1.3` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Play2BReal/NFC-Login" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite Flipper s računalom putem USB HID-a ili BLE HID-a i otvorite `Apps → NFC → NFC Login` (prvo pokretanje nudi neobaveznu AES-256-CBC lozinku vezanu za sigurnosnu enklavu Flippera).
- Odaberite `Add NFC Card` (ili uvezite iz `.nfc`), imenujte je, prislonite oznaku i dodijelite lozinku; spremljenim unosima upravljajte u `List Cards` (pohranjeno u `/ext/apps_data/nfc_login`).
- Odaberite `Start Scan` i prislonite registriranu oznaku za automatsko upisivanje njezine lozinke; pritisnite `Back` za zaustavljanje skeniranja.
- U `Settings` promijenite USB/BLE način rada, podesite kašnjenja, ponašanje tipke Enter, `.kl` rasporede (`/ext/badusb/assets/layouts`) ili `Active Scan` (`ON` održava polje aktivnim; `OFF` traži pritisak `OK` za svako skeniranje).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Play2BReal/NFC-Login)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_login)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
