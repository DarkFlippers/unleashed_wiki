---
title: "SSH Runner"
description: "Pokreće SSH naredbe i skripte sa SD kartice putem dodatne ploče ESP32-S3 + W5500 (LAN/Wi-Fi)."
pack: extra
category: "GPIO"
appid: "ssh_runner"
lastUpdated: false
original: ["https://scx.tw/links", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner"]
---
# SSH Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssh_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Pokreće SSH naredbe i skripte sa SD kartice putem dodatne ploče ESP32-S3 + W5500 (LAN/Wi-Fi).

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/ssh_runner.fap` |
| **Autor** | SeanChangX |
| **Verzija** | `0.3` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite dodatnu ploču ESP32-S3 + W5500 (LAN/Wi-Fi) putem UART-a (`TX` 13 / `RX` 14).
- Otvorite `Apps → GPIO → ESP32 → SSH Runner`, postavite `Transport`, `Protocol`, `Auth` i `Host Key` / `Trusted Keys`, zatim odaberite `Connect`.
- Spremite `.conf` profile poslužitelja i skripte sa SD kartice u `/ext/apps_data/ssh_runner` ili pokrenite `Link Test 1 MiB` za testiranje propusnosti.

## Napomene paketa

SSH klijent putem LAN-a ili 2,4 GHz Wi-Fi veze preko dodatne ploče ESP32-S3 + W5500 — spremljeni poslužitelji, autentifikacija ključem/lozinkom, prikvačivanje ključa poslužitelja i skripte sa SD kartice.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://scx.tw/links)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
