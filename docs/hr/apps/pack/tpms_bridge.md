---
title: "TPMS Bridge"
description: "Očitava senzore tlaka u gumama automobila: 39 protokola, tlak, temperatura i signal."
pack: extra
category: "Sub-GHz"
appid: "tpms_bridge"
lastUpdated: false
original: ["https://github.com/VishovVladimir/flipper-zero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge"]
---
# TPMS Bridge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms_bridge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Očitava senzore tlaka u gumama automobila: 39 protokola, tlak, temperatura i signal.

![Snimka zaslona aplikacije TPMS Bridge na Flipper Zero](/pack/screens/tpms_bridge.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Sub-GHz |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/Sensors/tpms_bridge.fap` |
| **Autor** | Vishov Vladimir |
| **Verzija** | `1.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/tpms_bridge) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/VishovVladimir/flipper-zero-tpms" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → Sensors → TPMS Bridge` za istovremeno skeniranje 39 automobilskih TPMS protokola putem CC1101.
- Pregledajte otkrivene senzore s razinama signala na zaslonu i otvorite bilo koju stavku za očitanja tlaka, temperature i detalja.
- Dekodirani okviri također se struje kao JSON po retcima putem USB CLI-ja za opcijsko crtanje grafova na računalu i CSV izvoz.
- Napomena: Jeep/Citroen i Schrader 3039/Subaru SMD3MA4 dijele preklapajuće formate okvira što može skalirati prikazani tlak.

## Napomene paketa

Očitava TPMS senzore tlaka u gumama.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/VishovVladimir/flipper-zero-tpms)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge)
- [Flipper Lab katalog](https://lab.flipper.net/apps/tpms_bridge)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
