---
title: "CAN Commander"
description: "Dijagnostički i analitički alat za CAN sabirnicu s vanjskim MCP2515/CAN modulima: osluškivanje okvira, slanje poruka i nadzor prometa na sabirnici."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Dijagnostički i analitički alat za CAN sabirnicu s vanjskim MCP2515/CAN modulima: osluškivanje okvira, slanje poruka i nadzor prometa na sabirnici.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/can_commander.fap` |
| **Autor** | MatthewKuKanich |
| **Verzija** | `2.3` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite vanjski MCP2515/CAN modul na Flipper UART (`TX` 13 / `RX` 14) i po potrebi na 5V (pin 1).
- Otvorite `Apps → GPIO → CAN Commander` za podešavanje postavki i filtara `CAN0`/`CAN1`, praćenje prometa ili ubacivanje prilagođenih bajtova.
- Upravljajte `.cfg` profilima, DBC konfiguracijama i skupovima utora u `/ext/apps_data/can_commander/`.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/MatthewKuKanich/CAN_Commander)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
