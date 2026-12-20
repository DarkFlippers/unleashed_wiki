---
title: "Filter Scout"
description: "Emulira ključ iz .nfc zapisa i prikazuje koje filtre protiv kloniranja čitač pokreće te koje oznake prolaze kroz njih. Čitači Vizit (Ultralight EV1) i Iron Logic (MIFARE Classic). Test tag pokreće filtre Vizit ili Iron Logic čitača na oznaci."
pack: base
category: "NFC"
appid: "filter_scout"
lastUpdated: false
original: ["https://github.com/DarkFlippers/filter-scout", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout"]
---
# Filter Scout

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/filter_scout.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">NFC / Access</span>
</div>

Emulira ključ iz .nfc zapisa i prikazuje koje filtre protiv kloniranja čitač pokreće te koje oznake prolaze kroz njih. Čitači Vizit (Ultralight EV1) i Iron Logic (MIFARE Classic). Test tag pokreće filtre Vizit ili Iron Logic čitača na oznaci.

![Snimka zaslona aplikacije Filter Scout na Flipper Zero](/pack/screens/filter_scout.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | NFC |
| **Podmapa** | `Access` |
| **Putanja na SD kartici** | `/ext/apps/NFC/Access/filter_scout.fap` |
| **Autor** | mishamyte |
| **Verzija** | `1.7` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Otvorite `Apps → NFC → Access → Filter Scout` i odaberite `Scan reader` (ugrađeni ključ) ili `Advanced scan` (vlastiti `.nfc` dump iz `/ext/nfc`).
- Prislonite Flipper na čitač Vizit (Ultralight EV1) ili Iron Logic (MIFARE Classic) kako biste vidjeli koji su filtri protiv kloniranja aktivni.
- Pritisnite `OK` za pojedinosti provjere ili `Right` za kompatibilne prazne medije; koristite `Test tag` za testiranje filtara čitača na fizičkoj oznaci.

## Napomene paketa

Emulirajte ključ iz .nfc zapisa i vidite koje filtre protiv kloniranja pokreće čitač Vizit ili Iron Logic te koje oznake prolaze. Test tag pokreće filtre Vizit ili Iron Logic čitača na oznaci.

## Kako preuzeti

Predinstalirano u zadanoj Unleashed inačici i e inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/DarkFlippers/filter-scout)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
