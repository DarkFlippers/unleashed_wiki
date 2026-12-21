---
title: "Telink SWS"
description: "Telink SWire (SWS) master: detekcija, čitanje RAM-a i registara te ispis SPI flash memorije."
pack: extra
category: "GPIO"
appid: "telink_sws"
lastUpdated: false
original: ["https://github.com/ngxson/flipper-telink", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws"]
---
# Telink SWS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/telink_sws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Telink SWire (SWS) master: detekcija, čitanje RAM-a i registara te ispis SPI flash memorije.

![Snimka zaslona aplikacije Telink SWS na Flipper Zero](/pack/screens/telink_sws.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Programmers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Programmers/telink_sws.fap` |
| **Autor** | ngxson |
| **Verzija** | `0.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/telink_sws) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/ngxson/flipper-telink" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite ciljni `SWS` na Flipper `C0` (`pin 16`), `C1` (`pin 15`) ili `C3` (`pin 7`), ciljni `VCC` na `3V3` (`pin 9`) i `GND` na `GND`.
- Otvorite `Apps → GPIO → Programmers → Telink SWS` i pokrenite `sws help` putem Flipper CLI-ja za prikaz naredbi te stanja pinova i vremenskih parametara.
- Inicijalizirajte TLSR čip naredbama `sws power on`, `sws pin c0` i `sws act`, zatim ga identificirajte putem `sws id` i `sws jedec`.
- Spremite provjerenu kopiju SPI flash memorije na SD karticu naredbama poput `sws dump 0 0x80000 /ext/fw.bin`.

## Napomene paketa

SWire (SWS) master za čipove Telink TLSR — detekcija, čitanje RAM-a/registara i dump SPI flasha putem bitbanga, upravljano CLI naredbom `sws`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/ngxson/flipper-telink)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Flipper Lab katalog](https://lab.flipper.net/apps/telink_sws)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
