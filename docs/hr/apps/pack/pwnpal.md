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

![Snimka zaslona aplikacije Pwnpal na Flipper Zero](/pack/screens/pwnpal.png)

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

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/mrq1911/pwnpal" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite ESP32 Wi-Fi ploču s učitanom pwnpal inačicom Maraudera (npr. Feberis Pro ili kompatibilni ESP32/S2/S3) putem UART-a (`TX` 13 / `RX` 14) i `5V` (pin 1).
- Otvorite `Apps → GPIO → ESP32 → Pwnpal` za emitiranje/prisluškivanje pwngrid čvorova, pregled pristupnih točaka s jačinom signala i QR kartama te odabir načina `Wardrive` (samo PMKID), `Roam`, `Siege` ili `Auto`.
- Dobrovoljno pridruživanje (PMKID), ciljano deauth isključivanje (handshakeovi) i otkrivanje skrivenog ESSID-a zahtijevaju potvrdu pristanka (samo za ovlaštenu upotrebu); po potrebi uključite štednju baterije.
- Snimke se spremaju u `/ext/apps_data/pwnpal/` kao `.pcap` datoteke po BSSID-u (spremne za hashcat `-m 22000`) i WiGLE-kompatibilni GPS zapisi `wardrive.csv`.

## Napomene paketa

Potpuni Pwnagotchi na Flipperu + ESP32 — sprijateljuje se s drugim Pwnagotchijima preko pwngrida, hvata WPA/WPA2 rukovanja i PMKID-ove, otkriva skrivene SSID-ove i provodi GPS wardriving.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/mrq1911/pwnpal)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
