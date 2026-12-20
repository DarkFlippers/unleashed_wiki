---
title: "MagSpoof"
description: "Omogućuje bežični prijenos podataka magnetne trake."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Omogućuje bežični prijenos podataka magnetne trake.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/magspoof.fap` |
| **Autor** | Zachary Weiss |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/magspoof) |

## Kako koristiti

- Spojite MagSpoof odašiljačku zavojnicu/upravljački sklop (ili čitač) na podesive Flipper GPIO pinove i po potrebi 5V (pin 1).
- Spremite datoteke magnetskih zapisa u `/ext/mag` ili `/ext/magspoof`, zatim otvorite `Apps → GPIO → MagSpoof`.
- Konfigurirajte `Input pin`, `Output pin`, `TX via`, `Clock`, `Track`, `Reverse`, `Repeat` i `Interpacket`, zatim odaberite `Emulate`.

## Napomene paketa

Način čitanja autora hummusec + ispravci GPIO-a i napajanja.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/zacharyweiss/magspoof_flipper)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Flipper Lab katalog](https://lab.flipper.net/apps/magspoof)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
