---
title: "SH1106 Test"
description: "Strumento diagnostico per display OLED I2C SH1106 128x64."
pack: extra
category: "GPIO"
appid: "gbhobbytech_sh1106_test"
lastUpdated: false
original: ["https://github.com/gbhobbytech/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test"]
---
# SH1106 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_sh1106_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Strumento diagnostico per display OLED I2C SH1106 128x64.

![Screenshot di SH1106 Test su Flipper Zero](/pack/screens/gbhobbytech_sh1106_test.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Displays` |
| **Percorso SD** | `/ext/apps/GPIO/Displays/gbhobbytech_sh1106_test.fap` |
| **Autore** | gbhobbytech |
| **Versione** | `0.5` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/gbhobbytech_sh1106_test) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/gbhobbytech/ssd1306_test" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un OLED I2C SH1106 128×64 a `GND` (pin 18), `3.3V` (pin 9), `SCL` `C0` (pin 16) e `SDA` `C1` (pin 15); mantieni le linee dati I2C a logica `3.3V` (evita `5V` salvo necessità solo per VCC).
- Apri `Apps → GPIO → Displays → SH1106 Test` per eseguire scanner/auto-rilevamento I2C, benchmark FPS, Clock + Status Board (batteria/data/nome dispositivo, compatibile barra gialla) e pattern di test pixel morti/griglia/zone colore.
- Regola contrasto (`0`–`255`), inversione, ribaltamento H/V, accensione forzata, alimentazione, modalità mono/barra gialla o scorrimento hardware orizzontale/diagonale a 8 velocità; salva in `/ext/apps_data/gbhobbytech_sh1106_test`.

## Note del pacchetto

Diagnostica OLED I2C SH1106 128x64: pannello clock/stato, pattern di test, scanner I2C, benchmark FPS e scorrimento software (porting di SSD1306 Test di martin bogomolni).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/gbhobbytech/ssd1306_test)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
