---
title: "[WS2812B] LED Tester"
description: "App tester per LED WS2812B, pensata per verificare il corretto funzionamento dei LED WS2812B."
pack: extra
category: "GPIO"
appid: "ws2812b_tester_app"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester"]
---
# [WS2812B] LED Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ws2812b_tester_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

App tester per LED WS2812B, pensata per verificare il corretto funzionamento dei LED WS2812B.

![Screenshot di [WS2812B] LED Tester su Flipper Zero](/pack/screens/ws2812b_tester_app.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/ws2812b_tester_app.fap` |
| **Autore** | jamisonderek |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/ws2812b_tester_app) |

## Come usarla

- Collega la linea dati WS2812B a un pin GPIO supportato (`A4`, `A6`, `A7`, `B2`, `B3` o `C3`); rispetta i limiti di corrente (3V3 max 1200mA, 5V pin 1 max 1000mA).
- Apri `Apps → GPIO → Testers → [WS2812B] LED Tester` e seleziona `Test WS2812B`.
- Imposta `LED Pin`, `LED Count`, `LED Pattern`, `LED Brightness` e attiva `+5V pin` solo se alimenti i LED dal pin 1.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/ws2812b_tester_app)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
