---
title: "NFC Apdu Spy"
description: "Emulira ISO14443-4A karticu i bilježi sve APDU naredbe s telefona."
pack: extra
category: "NFC"
appid: "nfc_apdu_spy"
lastUpdated: false
original: ["https://github.com/Menrix/NFC_Apdu_Spy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy"]
---
# NFC Apdu Spy

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_apdu_spy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Emulira ISO14443-4A karticu i bilježi sve APDU naredbe s telefona.

![Snimka zaslona aplikacije NFC Apdu Spy na Flipper Zero](/pack/screens/nfc_apdu_spy.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/nfc_apdu_spy.fap` |
| **Autor** | Menrix (Don_Key_Moustache) |
| **Verzija** | `1.0.2` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Menrix/NFC_Apdu_Spy" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → NFC Apdu Spy`, odaberite `.txt` profil u `/ext/apps_data/nfc_apdu_spy/profiles` (ili upotrijebite `Scan` na stvarnoj oznaci za izradu novog) i pokrenite praćenje.
- Prislonite telefon ili čitač na Flipper za emulaciju ISO14443-4A / ISO-DEP oznake i prikaz dvosmjernih APDU naredbi i odgovora uživo; pri izlazu spremite vremenski označene `.txt` zapise u `/ext/apps_data/nfc_apdu_spy`.
- Kontrole: `Left`/`Right` ili dugi `OK` prebacuju 1-bitni/sivi prikaz, `Back` zaustavlja praćenje (uz upit za spremanje), a dugi `OK` na popisu oznaka preimenuje ili briše profil.
- Uredite `.txt` datoteke profila s poljima `# Name`, `UID`, `ATQA`, `SAK`, `ATS` i pravilima `<APDU> <reply>` (koristite `*` kao zamjenski zadani odgovor).

## Napomene paketa

Emulira ISO14443-4A / ISO-DEP oznaku s izmjenjivim profilima te bilježi sve APDU naredbe i odgovore uživo i u `apps_data/nfc_apdu_spy`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Menrix/NFC_Apdu_Spy)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_apdu_spy)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
