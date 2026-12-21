---
title: "SH1106 Test"
description: "Dijagnostički alat za I2C OLED zaslone SH1106 128x64."
pack: extra
category: "GPIO"
appid: "gbhobbytech_sh1106_test"
lastUpdated: false
original: ["https://github.com/gbhobbytech/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test"]
---
# SH1106 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_sh1106_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Dijagnostički alat za I2C OLED zaslone SH1106 128x64.

![Snimka zaslona aplikacije SH1106 Test na Flipper Zero](/pack/screens/gbhobbytech_sh1106_test.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Displays` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Displays/gbhobbytech_sh1106_test.fap` |
| **Autor** | gbhobbytech |
| **Verzija** | `0.5` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/gbhobbytech_sh1106_test) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/gbhobbytech/ssd1306_test" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite SH1106 128×64 I2C OLED zaslon na `GND` (pin 18), `3.3V` (pin 9), `SCL` `C0` (pin 16) i `SDA` `C1` (pin 15); održavajte I2C podatkovne linije na `3.3V` logici (izbjegavajte `5V` osim ako nije nužno samo za VCC).
- Otvorite `Apps → GPIO → Displays → SH1106 Test` za pokretanje I2C skenera/automatske detekcije, FPS testa, sata i statusne ploče (baterija/datum/naziv uređaja, s podrškom za žutu traku) te testnih uzoraka za mrtve piksele/mrežu/zone boja.
- Podesite kontrast (`0`–`255`), inverziju, H/V zrcaljenje, prisilno uključivanje svih piksela, napajanje, mono/žutu traku ili 8-brzinsko hardversko vodoravno/dijagonalno pomicanje; sprema se u `/ext/apps_data/gbhobbytech_sh1106_test`.

## Napomene paketa

Dijagnostika za SH1106 128x64 I2C OLED zaslone — sat/statusna ploča, testni uzorci, I2C skener, FPS benchmark i softversko pomicanje (port alata SSD1306 Test autora martin bogomolni).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/gbhobbytech/ssd1306_test)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Flipper Lab katalog](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
