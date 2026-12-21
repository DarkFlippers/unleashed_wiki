---
title: "Mouse Jacker MS"
description: "Aplikacija Mouse Jacker MS za Flipper Zero (GPIO)."
pack: extra
category: "GPIO"
appid: "nrf24_mouse_jacker_ms"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mousejacker_ms"]
---
# Mouse Jacker MS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_mouse_jacker_ms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Aplikacija Mouse Jacker MS za Flipper Zero (GPIO).

![Snimka zaslona aplikacije Mouse Jacker MS na Flipper Zero](/pack/screens/nrf24_mouse_jacker_ms.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `NRF24` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/NRF24/nrf24_mouse_jacker_ms.fap` |
| **Autor** | bolknote |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/hangman) |

## Kako koristiti

- Spojite modul nRF24L01+ na Flipper SPI (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) i `B2` (pin 6).
- Spremite `.txt` skripte ili ciljne datoteke u `/ext/mousejacker` (ili zapise prisluškivanja u `/ext/apps_data/nrf24_sniffer_ms`).
- Otvorite `Apps → GPIO → NRF24 → Mouse Jacker MS` za odabir cilja i pokretanje skripti.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/mousejacker_ms)
- [Flipper Lab katalog](https://lab.flipper.net/apps/hangman)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
