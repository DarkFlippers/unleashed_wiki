---
title: "IFTTT Btn"
description: "Pokreće IFTTT webhookove putem Wi-Fi mreže pomoću vanjske ESP8266 ploče spojene na GPIO."
pack: extra
category: "GPIO"
appid: "esp8266_ifttt_virtual_button"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt"]
---
# IFTTT Btn

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_ifttt_virtual_button.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Pokreće IFTTT webhookove putem Wi-Fi mreže pomoću vanjske ESP8266 ploče spojene na GPIO.

![Snimka zaslona aplikacije IFTTT Btn na Flipper Zero](/pack/screens/esp8266_ifttt_virtual_button.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `ESP8266` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/ESP8266/esp8266_ifttt_virtual_button.fap` |
| **Autor** | bolknote |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/hangman) |

## Kako koristiti

- Spojite ESP8266 ploču na Flipper UART (`TX` 13 / `RX` 14) i postavite vjerodajnice u `/ext/apps_data/ifttt/config/config.settings`.
- Otvorite `Apps → GPIO → ESP8266 → IFTTT Btn` i odaberite `Send IFTTT command` za pokretanje svog webhooka.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt)
- [Flipper Lab katalog](https://lab.flipper.net/apps/hangman)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
