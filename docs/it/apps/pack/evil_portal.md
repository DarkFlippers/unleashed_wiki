---
title: "Evil Portal"
description: "Crea un access point Wi-Fi con captive portal malevolo (Evil Portal)."
pack: extra
category: "GPIO"
appid: "evil_portal"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_evil_portal"]
---
# Evil Portal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/evil_portal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Crea un access point Wi-Fi con captive portal malevolo (Evil Portal).

![Screenshot di Evil Portal su Flipper Zero](/pack/screens/evil_portal.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/evil_portal.fap` |
| **Autore** | bigbrodude6119 |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/hangman) |

## Come usarla

- Collega una scheda ESP32 con firmware per Evil Portal via UART (`TX` 13 / `RX` 14) e 5V (pin 1).
- Posiziona i file HTML del portale e i file di configurazione in `/ext/apps_data/evil_portal`.
- Apri `Apps → GPIO → ESP32 → Evil Portal` per avviare l'AP captive portal e monitorare i dati inviati.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_evil_portal)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
