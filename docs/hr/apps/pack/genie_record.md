---
title: "Genie Door Recorder"
description: "Izdvaja kodove s Genie daljinskog upravljača garažnih vrata u .GNE datoteku i reproducira .GNE datoteku prema Genie otvaraču garažnih vrata."
pack: extra
category: "Sub-GHz"
appid: "genie_record"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder"]
---
# Genie Door Recorder

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/genie_record.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Izdvaja kodove s Genie daljinskog upravljača garažnih vrata u .GNE datoteku i reproducira .GNE datoteku prema Genie otvaraču garažnih vrata.

![Snimka zaslona aplikacije Genie Door Recorder na Flipper Zero](/pack/screens/genie_record.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Sub-GHz |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/genie_record.fap` |
| **Autor** | jamisonderek |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/genie_record) |

## Kako koristiti

- Otvorite `Apps → Sub-GHz → Genie Door Recorder` i podesite `Frequency` i `Genie File` u `Config`.
- Odaberite `Learn` za izdvajanje kodova garažnog daljinskog upravljača Genie u `.GNE` datoteku, zatim `Send` za reprodukciju prema pogonu vrata.
- Datoteke se spremaju u `/ext/apps_data` (`.txt` / `.GNE`), uz podršku GPIO `A7 (pin 2)` za signalni I/O.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/jamisonderek/flipper-zero-tutorials)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/genie-recorder)
- [Flipper Lab katalog](https://lab.flipper.net/apps/genie_record)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
