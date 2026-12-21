---
title: "Nearby Files"
description: "Preglednik datoteka s GPS podrškom koji prikazuje datoteke poredane po udaljenosti od vaše trenutne lokacije."
pack: base
category: "GPIO"
appid: "nearby_files"
lastUpdated: false
original: ["https://github.com/Stichoza/flipper-nearby-files", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files"]
---
# Nearby Files

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nearby_files.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / GPS</span>
</div>

Preglednik datoteka s GPS podrškom koji prikazuje datoteke poredane po udaljenosti od vaše trenutne lokacije.

![Snimka zaslona aplikacije Nearby Files na Flipper Zero](/pack/screens/nearby_files.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `GPS` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/GPS/nearby_files.fap` |
| **Autor** | Stichoza |
| **Verzija** | `1.8` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/nearby_files) |

## Kako koristiti

- Otvorite `Apps → GPIO → GPS → Nearby Files` i odaberite `UART module (NMEA)` ili `Companion app (RPC)` uz odgovarajuću brzinu prijenosa.
- Za UART GPS spojite `3.3V` (pin 9), `GND` (pin 11), `TX 13` na GPS RX i `RX 14` na GPS TX (postavite `Listen UART` na `None` ako je nestabilno).
- Pregledavajte geolocirane `.sub`, `.nfc`, `.rfid` i `.ibtn` datoteke poredane po udaljenosti i kliknite bilo koju stavku za pokretanje njezine izvorne aplikacije.

## Napomene paketa

S opcijom dodavanja u datoteku i postavkama GPS brzine prijenosa (baudrate).

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/apps/nearby-files)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Stichoza/flipper-nearby-files)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/nearby_files)
- [Flipper Lab katalog](https://lab.flipper.net/apps/nearby_files)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
