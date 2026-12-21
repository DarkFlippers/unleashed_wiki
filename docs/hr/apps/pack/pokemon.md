---
title: "Pokemon Trade Tool"
description: "Razmjena Pokemona između Flipper Zero i Game Boya; podržava nejapanske igre I. i II. generacije."
pack: extra
category: "GPIO"
appid: "pokemon"
lastUpdated: false
original: ["https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading"]
---
# Pokemon Trade Tool

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pokemon.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Razmjena Pokemona između Flipper Zero i Game Boya; podržava nejapanske igre I. i II. generacije.

![Snimka zaslona aplikacije Pokemon Trade Tool na Flipper Zero](/pack/screens/pokemon.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/pokemon.fap` |
| **Autor** | Kris Bahnsen, Esteban Fuentealba, ProteanReverie, Darryn Cull |
| **Verzija** | `[2, 3]` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/pokemon) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite Game Boy Color link kabel (ili GB Link modul) na Flipper GPIO i dodijelite `SI`/`SO` pod `Select EXT Pinout`.
- Otvorite `Apps → GPIO → Pokemon Trade Tool` i odaberite `Gen I (R/B/Y non-JPN)` ili `Gen II (G/S/C non-JPN)` — NEMOJTE razmjenjivati s japanskim kartridžima jer to može oštetiti ili obrisati spremljenu igru.
- Prilagodite Pokemona, nadimak, razinu, poteze, EV/IV, OT ime/ID, Gen I tipove ili Gen II predmet, Shiny status, spol, Pokerus i Unown oblik.
- Pokrenite `Trade PKMN` (razmijenjeni Pokemoni ostaju u memoriji Flippera pa možete izaći, urediti ih i vratiti natrag) ili koristite `Reset Connection` za ponovno pokretanje veze.

## Napomene paketa

Ažuriranja autora R4g3D.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/kbembedded/Flipper-Zero-Game-Boy-Pokemon-Trading)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gb-pokemon-trading)
- [Flipper Lab katalog](https://lab.flipper.net/apps/pokemon)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
