---
title: "ProtoView"
description: "Alat za otkrivanje, vizualizaciju, uređivanje i ponovnu reprodukciju digitalnih signala."
pack: base
category: "Sub-GHz"
appid: "protoview"
lastUpdated: false
original: ["https://github.com/antirez/protoview", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview"]
---
# ProtoView

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/protoview.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Alat za otkrivanje, vizualizaciju, uređivanje i ponovnu reprodukciju digitalnih signala.

![Snimka zaslona aplikacije ProtoView na Flipper Zero](/pack/screens/protoview.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Sub-GHz |
| **Podmapa** | `Analyzers` |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/Analyzers/protoview.fap` |
| **Autor** | @antirez & (fixes by @xMasterX) |
| **Verzija** | `1.3` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/protoview) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/antirez/protoview" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → Analyzers → ProtoView` za hvatanje i vizualizaciju sirovih Sub-GHz nizova impulsa.
- Pritisnite `Left` i `Right` za prebacivanje između prikaza valnog oblika, postavki frekvencije/modulacije, dekodera protokola i zaslona za uređivanje/ponavljanje; pritisnite `Back` za povratak na najdulji koherentni signal.
- Ugrađeni dekoderi prepoznaju TPMS senzore (Renault, Toyota, Schrader, Citroen, Ford), Microchip HCS200/300/301 KeeLoq, termometar Oregon v2 i daljinske upravljače PT2262/SC5262.
- Dekodirani signali mogu se ponovno uzorkovati u čiste teorijske širine impulsa i ponovno odaslati.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/antirez/protoview)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview)
- [Flipper Lab katalog](https://lab.flipper.net/apps/protoview)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
