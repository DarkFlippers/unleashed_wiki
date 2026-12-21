---
title: "SSD1306 Test"
description: "Dijagnostički alat za I2C OLED zaslone SSD1306 (128x64, dvobojne i jednobojne inačice)."
pack: extra
category: "GPIO"
appid: "ssd1306_test"
lastUpdated: false
original: ["https://github.com/martinbogo/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test"]
---
# SSD1306 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssd1306_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Dijagnostički alat za I2C OLED zaslone SSD1306 (128x64, dvobojne i jednobojne inačice).

![Snimka zaslona aplikacije SSD1306 Test na Flipper Zero](/pack/screens/ssd1306_test.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Displays` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Displays/ssd1306_test.fap` |
| **Autor** | martin bogomolni |
| **Verzija** | `1.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/ssd1306_test) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/martinbogo/ssd1306_test" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite SSD1306 OLED: `VCC` → `3.3V` (`pin 9`), `GND` → `pin 18`, `SCL` → `C0` (`pin 16`), `SDA` → `C1` (`pin 15`) (I2C linije moraju podnositi 3.3V).
- Otvorite `Apps → GPIO → Displays → SSD1306 Test` za automatsko prepoznavanje I2C adrese i pokretanje dijagnostike ili sata i statusne ploče uživo.
- Testirajte piksele i raspored uzorcima (bijelo/crno, šahovnica, linije, obrub, zona boja, popuna stranice, gradijent, oblici/tekst) i 8-brzinskim hardverskim pomicanjem.
- Podesite kontrast (`0`–`255`), naredbe za inverziju/zrcaljenje/napajanje ili prebacite između mono i načina žute trake; stanje se sprema u `/ext/apps_data/ssd1306_test`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/martinbogo/ssd1306_test)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test)
- [Flipper Lab katalog](https://lab.flipper.net/apps/ssd1306_test)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
