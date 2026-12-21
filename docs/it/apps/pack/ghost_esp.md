---
title: "Ghost ESP"
description: "App companion per il firmware Ghost ESP su scheda ESP32 esterna: scansione Wi-Fi e BLE, attacchi e strumenti pacchetti."
pack: extra
category: "GPIO"
appid: "ghost_esp"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app"]
---
# Ghost ESP

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ghost_esp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

App companion per il firmware Ghost ESP su scheda ESP32 esterna: scansione Wi-Fi e BLE, attacchi e strumenti pacchetti.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/ghost_esp.fap` |
| **Autore** | bolknote |
| **Versione** | `1.8.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/hangman) |

## Come usarla

- Collega una scheda ESP32 con firmware Ghost ESP alla UART (`TX` 13 / `RX` 14) o LPUART (`C0`/`C1`), con 5V (pin 1) se necessario.
- Apri `Apps → GPIO → ESP32 → Ghost ESP` per usare `Network Scan`, `Evil Portal`, `WiFi Connection`, `AirTag`, `Flipper & Skimmer` e `IoT Control`.
- Salva l'HTML del portale in `/ext/apps_data/ghost/html`; log, catture e `settings.ini` risiedono in `/ext/apps_data/ghost_esp/`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ghost_esp_app)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
