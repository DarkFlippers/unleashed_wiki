---
title: "Pwnpal"
description: "Potpuni Pwnagotchi na Flipperu + ESP32: sprijateljuje se s drugim Pwnagotchijima putem pwngrida, hvata WPA/WPA2 rukovanja i PMKID-ove, otkriva skrivene SSID-ove, provodi GPS wardriving i razvija vlastitu osobnost. Samo za ovlaštenu upotrebu; hvatanje i deauth isključeni su iza suglasnosti."
pack: extra
category: "GPIO"
appid: "pwnpal"
lastUpdated: false
original: ["https://github.com/mrq1911/pwnpal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal"]
---
# Pwnpal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pwnpal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Potpuni Pwnagotchi na Flipperu + ESP32: sprijateljuje se s drugim Pwnagotchijima putem pwngrida, hvata WPA/WPA2 rukovanja i PMKID-ove, otkriva skrivene SSID-ove, provodi GPS wardriving i razvija vlastitu osobnost. Samo za ovlaštenu upotrebu; hvatanje i deauth isključeni su iza suglasnosti.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/pwnpal.fap` |
| **Autor** | mrq1911 |
| **Verzija** | `3.0.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite kompatibilnu ESP32 ploču putem UART-a (`TX` 13 / `RX` 14) i 5V (pin 1).
- Otvorite `Apps → GPIO → ESP32 → Pwnpal` za skeniranje pristupnih točaka, komunikaciju s pwngrid čvorovima i snimanje GPS wardriving sesija.
- Hvatanje handshake/PMKID paketa i deauth ostaju onemogućeni iza potvrde suglasnosti (samo za ovlaštenu upotrebu); `.pcap` i CSV zapisi spremaju se u `/ext/apps_data/pwnpal/`.

## Napomene paketa

Potpuni Pwnagotchi na Flipperu + ESP32 — sprijateljuje se s drugim Pwnagotchijima preko pwngrida, hvata WPA/WPA2 rukovanja i PMKID-ove, otkriva skrivene SSID-ove i provodi GPS wardriving.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/mrq1911/pwnpal)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
