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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/DarkFlippers/filter-scout" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → Access → Filter Scout` i odaberite `Scan reader` (ugrađeni ključ) ili `Advanced scan` (vlastiti `.nfc` dump iz `/ext/nfc`; Ultralight automatski bira Vizit, MIFARE Classic bira Iron Logic).
- Prislonite Flipper na Vizit (MIFARE Ultralight EV1) ili Iron Logic (MIFARE Classic) portafonski čitač kako biste vidjeli koje provjere protiv kloniranja pokreće.
- Otkriva filtre kao što su Vizit `Gen1 backdoor` (`40`), provjere bajta proizvođača `GET_VERSION` (`60`) (`34` Mikron vs `04` NXP) i test pisanja stranice 3 `OTP write test`; pritisnite `OK` za detalje ili `Right` za kompatibilne prazne oznake.
- Koristite `Test tag` za odabir sustava Vizit ili Iron Logic i pokretanje njegovih filtara na fizičkoj oznaci prislonjenoj na stražnju stranu Flippera.

## Napomene paketa

Emulirajte ključ iz .nfc zapisa i vidite koje filtre protiv kloniranja pokreće čitač Vizit ili Iron Logic te koje oznake prolaze. Test tag pokreće filtre Vizit ili Iron Logic čitača na oznaci.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/DarkFlippers/filter-scout)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/filter-scout)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
