---
title: "Sub-GHz Bruteforcer"
description: "Sub-GHz BruteForcer iz Unleashed firmvera."
pack: base
category: "Sub-GHz"
appid: "subghz_bruteforcer"
lastUpdated: false
original: ["https://github.com/derskythe/flipperzero-subbrute", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute"]
---
# Sub-GHz Bruteforcer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_bruteforcer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sub-GHz BruteForcer iz Unleashed firmvera.

![Snimka zaslona aplikacije Sub-GHz Bruteforcer na Flipper Zero](/pack/screens/subghz_bruteforcer.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Sub-GHz |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/subghz_bruteforcer.fap` |
| **Autor** | @derskythe & xMasterX |
| **Verzija** | `4.3` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/derskythe/flipperzero-subbrute" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → Sub-GHz Bruteforcer`, odaberite protokol/frekvenciju tipkama `Up`/`Down` (zadano `CAME 12bit 433MHz`, ili `BF existing dump` na dnu za iteraciju 1–2 bajta vlastite `.sub` datoteke), podesite broj ponavljanja po protokolu tipkama `Left`/`Right` i pritisnite `OK`.
- Na zaslonu napada (dok je pauziran): `OK` pokreće/zaustavlja, `Left`/`Right` pomiče za `-1`/`+1` (držite za `-50`/`+50`), `Down` ponovno šalje trenutačni kôd, kratak pritisak na `Up` (`Save`) sprema `.sub` datoteku u `/ext/subghz`, a **držanje `Up`** otvara izbornik **Extra Settings**.
- U izborniku **Extra Settings** (držite `Up` dok je pauziran), mijenjajte vrijednosti tipkama `Left`/`Right` i pritisnite `OK` na `Show Extra` za prikaz svih opcija po protokolu (automatski se spremaju pri pritisku na `Back` u `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`):
- `TimeDelay` (`0`–`255` ms, zadano `6`): stanka između odaslanih kodova (kraća je brža, dulja pomaže sporim prijamnicima); `Repeats` (`1`–`100`): broj slanja po kodu (sinkronizirano s `Left`/`Right` na glavnom popisu).
- `Te` (`100`–`600` µs, prikazuje se na protokolima s `TE` poput Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 ili učitanih `.sub` datoteka s `TE`): zamjenjuje osnovni takt impulsa za odstupajuće oscilatore; `PT2262Code` (samo PT2262: `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001`): bira kôd tipke/otvaranja dodan nakon 8 DIP sklopki.

## Napomene paketa

izvorni autori Ganapati i xMasterX.

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/subghz/bruteforce)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/derskythe/flipperzero-subbrute)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
