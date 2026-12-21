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

![Screenshot di Pwnpal su Flipper Zero](/pack/screens/pwnpal.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/mrq1911/pwnpal" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega una scheda Wi-Fi ESP32 con il fork Marauder pwnpal (es. Feberis Pro o ESP32/S2/S3 compatibile) via UART (`TX` 13 / `RX` 14) e `5V` (pin 1).
- Apri `Apps → GPIO → ESP32 → Pwnpal` per trasmettere/rilevare peer pwngrid, sfogliare AP con barre segnale e QR mappa e scegliere le modalità `Wardrive` (solo PMKID), `Roam`, `Siege` o `Auto`.
- Associazione opt-in (PMKID), deauth mirato (handshake) e rivelazione ESSID nascosti restano dietro conferma esplicita (solo uso autorizzato); attiva il duty cycling di risparmio energetico se necessario.
- Le catture vengono salvate in `/ext/apps_data/pwnpal/` come file `.pcap` per BSSID (pronti per hashcat `-m 22000`) e log GPS `wardrive.csv` compatibili WiGLE.

## Note del pacchetto

Un Pwnagotchi completo su Flipper + ESP32: stringe amicizia con altri Pwnagotchi su pwngrid, cattura handshake WPA/WPA2 e PMKID, rivela SSID nascosti ed esegue wardriving GPS.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/mrq1911/pwnpal)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pwnpal)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
