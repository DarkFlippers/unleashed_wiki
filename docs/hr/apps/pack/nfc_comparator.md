---
title: "NFC Comparator"
description: "Alat za provjeru je li fizička NFC kartica istovjetna spremljenoj digitalnoj kartici."
pack: extra
category: "NFC"
appid: "nfc_comparator"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Comparator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator"]
---
# NFC Comparator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_comparator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Alat za provjeru je li fizička NFC kartica istovjetna spremljenoj digitalnoj kartici.

![Snimka zaslona aplikacije NFC Comparator na Flipper Zero](/pack/screens/nfc_comparator.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/nfc_comparator.fap` |
| **Autor** | acegoal07 |
| **Verzija** | `2.3` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/acegoal07/FlipperZero_NFC_Comparator" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → NFC Comparator` i odaberite `Compare Tools` ili `Finder Tools`.
- Koristite `Select NFC Card` za odabir `.nfc` datoteke iz `/ext/nfc`, zatim pokrenite `Start Physical` (provjerava UID, duljinu UID-a, protokol) ili `Start Digital` (uspoređuje i NFC podatke).
- Koristite `Finder Tools` za pronalaženje odgovarajućih spremljenih `.nfc` datoteka za skeniranu fizičku karticu ili traženje digitalnih duplikata (uključujući djelomična podudaranja s istim UID-om i >80% podudaranja podataka).
- Otvorite `Settings` za uključivanje ili isključivanje opcije `Recursive Search` (zadano uključena) za pretraživanje podmapa unutar `/ext/nfc`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/acegoal07/FlipperZero_NFC_Comparator)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
