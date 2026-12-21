---
title: "SH1106 Test"
description: "Diagnosetool für SH1106 128x64 I2C-OLED-Displays."
pack: extra
category: "GPIO"
appid: "gbhobbytech_sh1106_test"
lastUpdated: false
original: ["https://github.com/gbhobbytech/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test"]
---
# SH1106 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_sh1106_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Diagnosetool für SH1106 128x64 I2C-OLED-Displays.

![SH1106 Test-Screenshot auf dem Flipper Zero](/pack/screens/gbhobbytech_sh1106_test.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Displays` |
| **SD-Pfad** | `/ext/apps/GPIO/Displays/gbhobbytech_sh1106_test.fap` |
| **Autor** | gbhobbytech |
| **Version** | `0.5` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/gbhobbytech_sh1106_test) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/gbhobbytech/ssd1306_test" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein SH1106-128×64-I2C-OLED mit `GND` (Pin 18), `3.3V` (Pin 9), `SCL` `C0` (Pin 16) und `SDA` `C1` (Pin 15); halte die I2C-Datenleitungen auf `3.3V`-Logik (vermeide `5V`, außer wenn ausdrücklich nur für VCC nötig).
- Öffne `Apps → GPIO → Displays → SH1106 Test` für I2C-Scanner/Auto-Erkennung, FPS-Benchmark, Uhr + Statusboard (Akku/Datum/Gerätename, mit Gelbbalken-Berücksichtigung) sowie Pixelfehler-/Raster-/Farbzonen-Testmuster.
- Stelle Kontrast (`0`–`255`), Invertierung, H/V-Spiegelung, Alles-An, Power, Mono-/Gelbbalken-Modus oder 8-stufiges horizontales/diagonales Hardware-Scrolling ein; speichert in `/ext/apps_data/gbhobbytech_sh1106_test`.

## Pack-Hinweise

Diagnose für SH1106 128x64 I2C-OLEDs – Uhr-/Statusanzeige, Testmuster, I2C-Scanner, FPS-Benchmark und Software-Scrolling (Portierung von SSD1306 Test von martin bogomolni).

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/gbhobbytech/ssd1306_test)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← Alle Pack-Apps](/de/apps/pack/)
