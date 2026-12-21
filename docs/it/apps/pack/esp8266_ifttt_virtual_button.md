---
title: "IFTTT Btn"
description: "Attiva webhook IFTTT via Wi-Fi utilizzando una scheda esterna ESP8266 collegata ai GPIO."
pack: extra
category: "GPIO"
appid: "esp8266_ifttt_virtual_button"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt"]
---
# IFTTT Btn

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_ifttt_virtual_button.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Attiva webhook IFTTT via Wi-Fi utilizzando una scheda esterna ESP8266 collegata ai GPIO.

![Screenshot di IFTTT Btn su Flipper Zero](/pack/screens/esp8266_ifttt_virtual_button.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP8266` |
| **Percorso SD** | `/ext/apps/GPIO/ESP8266/esp8266_ifttt_virtual_button.fap` |
| **Autore** | bolknote |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/hangman) |

## Come usarla

- Collega una scheda ESP8266 alla UART di Flipper (`TX` 13 / `RX` 14) e configura le credenziali in `/ext/apps_data/ifttt/config/config.settings`.
- Apri `Apps → GPIO → ESP8266 → IFTTT Btn` e seleziona `Send IFTTT command` per attivare il tuo webhook.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/hangman)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
