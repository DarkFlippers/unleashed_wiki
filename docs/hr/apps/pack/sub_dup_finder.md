---
title: "Sub Duplicate Finder"
description: "Pronalazi i uklanja duplicirane .sub datoteke iz pohrane."
pack: extra
category: "Sub-GHz"
appid: "sub_dup_finder"
lastUpdated: false
original: ["https://github.com/Endika/flipper-sub-dup", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup"]
---
# Sub Duplicate Finder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/sub_dup_finder.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Pronalazi i uklanja duplicirane .sub datoteke iz pohrane.

![Snimka zaslona aplikacije Sub Duplicate Finder na Flipper Zero](/pack/screens/sub_dup_finder.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Sub-GHz |
| **Podmapa** | `Files` |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/Files/sub_dup_finder.fap` |
| **Autor** | Endika |
| **Verzija** | `1.3.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/sub_dup_finder) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Endika/flipper-sub-dup" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → Files → Sub Duplicate Finder`, odaberite `Folder:` (`..` ide mapu iznad) i izaberite `[Use this folder]` (čuva se između pokretanja, zadano `/ext/subghz`).
- Pokrenite `Find Duplicates` za skeniranje `*.sub` datoteka u jednoj razini odabrane mape (podmape se ne skeniraju; najviše 128 datoteka po skeniranju).
- Kandidati se uspoređuju prema CRC32 i veličini, zatim se provjeravaju bajt po bajt prije nego što `Delete` ukloni odabranu `.sub` datoteku sa SD kartice.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Endika/flipper-sub-dup)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_sub_dup)
- [Flipper Lab katalog](https://lab.flipper.net/apps/sub_dup_finder)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
