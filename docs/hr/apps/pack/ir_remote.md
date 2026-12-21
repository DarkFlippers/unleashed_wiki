---
title: "IR Remote"
description: "Dodijelite bilo koju tipku IR daljinskog upravljača svakoj tipki D-pada na Flipperu za praktičnije upravljanje."
pack: extra
category: "Infrared"
appid: "ir_remote"
lastUpdated: false
original: ["https://github.com/Hong5489/ir_remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote"]
---
# IR Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Infracrveno</span>
</div>

Dodijelite bilo koju tipku IR daljinskog upravljača svakoj tipki D-pada na Flipperu za praktičnije upravljanje.

![Snimka zaslona aplikacije IR Remote na Flipper Zero](/pack/screens/ir_remote.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Infracrveno |
| **Putanja na SD kartici** | `/ext/apps/Infrared/ir_remote.fap` |
| **Autor** | @Hong5489 & @friebel & @d4ve10 |
| **Verzija** | `1.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Hong5489/ir_remote" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Postavite `.txt` mapiranja u `/ext/infrared/remote` (ili `/ext/ir_remote`): `REMOTE: /ext/infrared/<file>.ir` s nazivima signala za kratak pritisak (`UP`/`DOWN`/`LEFT`/`RIGHT`/`OK`/`BACK`) i držanje (`UPHOLD`..`OKHOLD`).
- Dodajte `REPEATSIGNAL: false` za isključenje ponavljanja pri držanju, odvojite do 11 daljinskih upravljača u jednoj datoteci praznim retcima i po želji odaberite unutarnji ili vanjski IR (podržan `5V` pin 1).
- Otvorite `Apps → Infrared → IR Remote`, odaberite `.txt` konfiguraciju, pritisnite ili držite tipke za odašiljanje te držite `Back` za izlaz.

## Napomene paketa

poboljšanja autora friebel — opcija zadržavanja tipke (Hold) i RAW podrška autora d4ve10.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Hong5489/ir_remote)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
