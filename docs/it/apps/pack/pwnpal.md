---
title: "Pwnpal"
description: "Un Pwnagotchi completo su Flipper Zero + ESP32: stringe amicizia con altri Pwnagotchi su pwngrid, cattura handshake WPA/WPA2 e PMKID, rivela SSID nascosti, fa wardriving GPS e sviluppa una personalità. Solo per uso autorizzato; cattura e deauth sono disattivati di default dietro conferma."
pack: extra
category: "GPIO"
appid: "pwnpal"
lastUpdated: false
original: ["https://github.com/mrq1911/pwnpal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal"]
---
# Pwnpal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pwnpal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Un Pwnagotchi completo su Flipper Zero + ESP32: stringe amicizia con altri Pwnagotchi su pwngrid, cattura handshake WPA/WPA2 e PMKID, rivela SSID nascosti, fa wardriving GPS e sviluppa una personalità. Solo per uso autorizzato; cattura e deauth sono disattivati di default dietro conferma.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/pwnpal.fap` |
| **Autore** | mrq1911 |
| **Versione** | `3.0.1` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega una scheda ESP32 compatibile via UART (`TX` 13 / `RX` 14) e 5V (pin 1).
- Apri `Apps → GPIO → ESP32 → Pwnpal` per scansionare gli AP, interagire con i peer pwngrid e registrare sessioni di wardriving GPS.
- Cattura handshake/PMKID e deauth restano disabilitati dietro una conferma esplicita (solo uso autorizzato); i log `.pcap` e CSV si salvano in `/ext/apps_data/pwnpal/`.

## Note del pacchetto

Un Pwnagotchi completo su Flipper + ESP32: stringe amicizia con altri Pwnagotchi su pwngrid, cattura handshake WPA/WPA2 e PMKID, rivela SSID nascosti ed esegue wardriving GPS.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/mrq1911/pwnpal)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
