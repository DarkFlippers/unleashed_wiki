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

- Collega un display OLED I2C SH1106 128x64 ai pin I2C di Flipper (`C0` SCL / `C1` SDA).
- Apri `Apps → GPIO → Displays → SH1106 Test` per eseguire lo scanner I2C, i pattern di test, il benchmark FPS, la schermata orologio/stato e le demo di scorrimento.
- Lo stato salvato viene memorizzato in `/ext/apps_data/gbhobbytech_sh1106_test`.

## Note del pacchetto

Diagnostica OLED I2C SH1106 128x64: pannello clock/stato, pattern di test, scanner I2C, benchmark FPS e scorrimento software (porting di SSD1306 Test di martin bogomolni).

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/gbhobbytech/ssd1306_test)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
