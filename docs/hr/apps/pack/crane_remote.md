---
title: "Telecrane Control"
description: "Šalje krivotvorene okvire daljinskim upravljačima dizalica tipa Telecrane (2FSK, 848,93 / 850,92 MHz)."
pack: extra
category: "Sub-GHz"
appid: "crane_remote"
lastUpdated: false
original: ["https://github.com/nmatt0/telecrane-contol", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote"]
---
# Telecrane Control

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/crane_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Šalje krivotvorene okvire daljinskim upravljačima dizalica tipa Telecrane (2FSK, 848,93 / 850,92 MHz).

![Snimka zaslona aplikacije Telecrane Control na Flipper Zero](/pack/screens/crane_remote.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Sub-GHz |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/crane_remote.fap` |
| **Autor** | nmatt0 |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/nmatt0/telecrane-contol" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → Telecrane Control` i odaberite `Sniff RC` (pretražuje kanale za hvatanje serijskog broja aktivnog daljinskog upravljača), `New RC from Serial` ili `My RCs`.
- Format serijskog broja je `C` + heksadecimalna znamenka kanala (`C0`–`CF`) + 6 decimalnih znamenki za 3 ID bajta (npr. `C8123456` = ch8); `ch8` (`848.934 MHz`) i `ch9` (`850.918 MHz`) provjereni su u eteru (koraci od `1.9843 MHz`).
- U `My RCs` držite `OK` na naredbi (`start`, `stop`, `up`, `down`, `north`, `south`, `east`, `west`, `aux 1-4`) za 2FSK odašiljanje dok držite tipku; otpuštanje šalje kratki završni signal mirovanja (osim za `STOP`).
- Spremljeni daljinski upravljači čuvaju se u `/ext/apps_data/crane_remote` uz zapise `debug.log` po sesiji; podržan je `5V GPIO` (pin 1) za vanjske RF module.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/nmatt0/telecrane-contol)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
