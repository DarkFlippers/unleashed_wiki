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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/MatthewKuKanich/CAN_Commander" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite ESP32 CAN Commander ploču (Rabbit Labs dvostruka sabirnica ili DIY ESP32-S3 + `SN65HVD230` za `CAN0` te opcijski `MCP2517FD`/`MCP2518FD`/`MCP2515` za `CAN1`) putem UART-a (`TX` 13 / `RX` 14) i `5V` (pin 1).
- Otvorite `Apps → GPIO → CAN Commander` za konfiguraciju sabirnica `CAN0`/`CAN1` i filtara, prikaz nadzornih ploča uživo, slanje OBD-II zahtjeva ili ponavljanje/ubrizgavanje CAN okvira (jedan aktivan alat odjednom).
- Pohranite `.cfg` postavke, DBC profile dekodiranja (`.dbcprof`) i Smart Injection profile (`.injprof`) u `/ext/apps_data/can_commander/`.
- Firmver ESP32 izlaže iste alate i putem USB serijskog sučelja ili opcijskog Wi-Fi TCP CLI-ja (zadano isključeno).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/MatthewKuKanich/CAN_Commander)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
