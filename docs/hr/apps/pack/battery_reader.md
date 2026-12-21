---
title: "I2C BMS Reader"
description: "Čitač SBS baterija i servisni alat za kontrolere TI BQ30/BQ40."
pack: extra
category: "GPIO"
appid: "battery_reader"
lastUpdated: false
original: ["https://github.com/gazirov/battery_reader", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader"]
---
# I2C BMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/battery_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Čitač SBS baterija i servisni alat za kontrolere TI BQ30/BQ40.

![Snimka zaslona aplikacije I2C BMS Reader na Flipper Zero](/pack/screens/battery_reader.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/battery_reader.fap` |
| **Autor** | gazirov |
| **Verzija** | `0.4.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/gazirov/battery_reader" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite SMBus/I2C sučelje pametne baterije (isključivo 3.3V logika) na Flipper `C0` (pin 16, `SCL`), `C1` (pin 15, `SDA`) i `GND`; bateriju napajajte iz vlastitog paketa, nikada s Flipper GPIO-a.
- Otvorite `Apps → GPIO → I2C BMS Reader` za skeniranje sabirnice, čitanje SBS pokazatelja (napon, struja, napunjenost, kapacitet, ciklusi, naponi po ćeliji) i izvoz datiranih izvješća na SD karticu.
- Automatski prepoznaje DJI profile `BQ40z307`/`BQ9003` i `BQ30z55`/`BQ30z554` uz DJI/TI predloške `Unseal` i `Full Access`, `Clear PF` uz zadržavanje za potvrdu i `Seal / Reset Access`.
- Sigurnost: otklonite fizičke kvarove prije brisanja PF zastavice, uvijek ponovno zaključajte nakon servisiranja i izbjegavajte oštećene pakete; pisanje na BQ30 blokirano je ako je bilo koja ćelija `< 3600 mV`, `> 4400 mV` ili je razlika `> 200 mV`.

## Napomene paketa

Čitač i servisni alat za SBS baterije s kontrolerima TI BQ30/BQ40 (putem I2C).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/gazirov/battery_reader)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/battery_reader)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
