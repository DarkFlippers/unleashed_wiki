---
title: "Hotspot Arcade"
description: "Ospita un hotspot di giochi multiplayer offline su una scheda Wi-Fi ESP32 (dev board S2 ufficiale, WROOM o C5)."
pack: extra
category: "GPIO"
appid: "hotspot_arcade"
lastUpdated: false
original: ["https://github.com/tarikbc/hotspot-arcade", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade"]
---
# Hotspot Arcade

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hotspot_arcade.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Ospita un hotspot di giochi multiplayer offline su una scheda Wi-Fi ESP32 (dev board S2 ufficiale, WROOM o C5).

![Screenshot di Hotspot Arcade su Flipper Zero](/pack/screens/hotspot_arcade.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/hotspot_arcade.fap` |
| **Autore** | Tarik Caramanico |
| **Versione** | `1.10.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/hotspot_arcade) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/tarikbc/hotspot-arcade" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega una scheda ESP32 supportata (WiFi Dev Board ufficiale `ESP32-S2`, `ESP32 WROOM` o `ESP32-C5`) via UART (`TX` 13 / `RX` 14) e `5V` (pin 1).
- Apri `Apps → GPIO → ESP32 → Hotspot Arcade`, scegli il modello di scheda e avvia l'AP Wi-Fi aperto; i telefoni vicini accedono dal browser tramite captive portal senza internet né app da installare.
- Flipper gestisce lobby e classifica mentre l'ESP32 ospita 20 giochi da telefono (`Trivia` da pacchetti SD, `Would You Rather`, `Word Scramble`, `Spectrum`, `Kiss Marry Kill`, `Secrets`) con avatar emoji e reazioni.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/tarikbc/hotspot-arcade)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/hotspot_arcade)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
