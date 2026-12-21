---
title: "MIFARE Classic Editor"
description: "Aplikacija za pregledavanje i uređivanje MIFARE Classic .nfc datoteka."
pack: base
category: "NFC"
appid: "mfc_editor"
lastUpdated: false
original: ["https://github.com/TollyH/flipper-apps/tree/main/mfc-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor"]
---
# MIFARE Classic Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mfc_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Aplikacija za pregledavanje i uređivanje MIFARE Classic .nfc datoteka.

![Snimka zaslona aplikacije MIFARE Classic Editor na Flipper Zero](/pack/screens/mfc_editor.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | NFC |
| **Podmapa** | `MIFARE` |
| **Putanja na SD kartici** | `/ext/apps/NFC/MIFARE/mfc_editor.fap` |
| **Autor** | TollyH |
| **Verzija** | `1.0` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/mfc_editor) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/TollyH/flipper-apps/tree/main/mfc-editor" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → MIFARE → MIFARE Classic Editor` i učitajte spremljeni MIFARE Classic Mini (0.3K), 1K ili 4K `.nfc` dump (4- ili 7-bajtni UID).
- Pregledavajte podatke po sektorima i blokovima za uređivanje sirovih blokova ili namjenskih polja (`UID`, `BCC`, `Manufacturer Bytes`, `Key A`, `Key B`, `Access Bits`, `User Byte`).
- Na karticama s 4-bajtnim UID-om koristite ugrađenu provjeru `BCC` za otkrivanje i ispravak neispravnih BCC bajtova; ako postoji `.shd` datoteka sjene za emulaciju, odaberite želite li urediti `.nfc` ili `.shd` datoteku.
- Vrijednosti u zagradama za pristupne bitove prikazuju očekivane kontrolne bitove i automatski se ispravljaju pri uređivanju; neispravni kontrolni bitovi trajno onemogućuju cijeli sektor na stvarnim karticama, a čitljivi `Key B` ne može služiti za autentifikaciju.

## Napomene paketa

uređivanje zapisa izravno na Flipperu.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/TollyH/flipper-apps/tree/main/mfc-editor)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/mfc_editor)
- [Flipper Lab katalog](https://lab.flipper.net/apps/mfc_editor)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
