---
title: "Marauder GUI"
description: "Popratna aplikacija za ESP32 Marauder — Wi-Fi/BT napadi, detektori i mrežni alati putem UART-a."
pack: extra
category: "GPIO"
appid: "marauder_gui"
lastUpdated: false
original: ["https://github.com/mel4mi/Marauder-GUI-Flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui"]
---
# Marauder GUI

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/marauder_gui.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Popratna aplikacija za ESP32 Marauder — Wi-Fi/BT napadi, detektori i mrežni alati putem UART-a.

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP32` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP32/marauder_gui.fap` |
| **Autor** | mel4mi |
| **Verzija** | `1.1` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

- Spojite ESP32 ploču s firmverom Marauder putem UART-a (`TX` 13 / `RX` 14) i 5V (pin 1).
- Otvorite `Apps → GPIO → ESP32 → Marauder GUI` za pristup izbornicima Wi-Fi/BT napada, detektora, PMKID, Recon, GPS i Tools.
- Spremajte `.pcap` snimke na SD karticu i pregledavajte ih u ugrađenom `.pcap` pregledniku; podaci aplikacije nalaze se u `/ext/apps_data/marauder_gui`.

## Napomene paketa

Popratna aplikacija za ESP32 Marauder s izbornicima — hvatanje PCAP zapisa na SD karticu uz preglednik spremljenih .pcap datoteka, PMKID opcije, GPS, izbornici Recon i Tools.

## Kako preuzeti

Predinstalirano u Unleashed e inačici. Za dodavanje u zadanu ili c inačicu preuzmite paket Extra iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/mel4mi/Marauder-GUI-Flipper)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/marauder_gui)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
