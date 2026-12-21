---
title: "SSD1306 Test"
description: "Diagnosetool für SSD1306 I2C-OLED-Displays (128x64, Yellow-Bar- und Monochrom-Varianten)."
pack: extra
category: "GPIO"
appid: "ssd1306_test"
lastUpdated: false
original: ["https://github.com/martinbogo/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test"]
---
# SSD1306 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssd1306_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Diagnosetool für SSD1306 I2C-OLED-Displays (128x64, Yellow-Bar- und Monochrom-Varianten).

![SSD1306 Test-Screenshot auf dem Flipper Zero](/pack/screens/ssd1306_test.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Displays` |
| **SD-Pfad** | `/ext/apps/GPIO/Displays/ssd1306_test.fap` |
| **Autor** | martin bogomolni |
| **Version** | `1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/ssd1306_test) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/martinbogo/ssd1306_test" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde das SSD1306-OLED: `VCC` → `3.3V` (`pin 9`), `GND` → `pin 18`, `SCL` → `C0` (`pin 16`), `SDA` → `C1` (`pin 15`) (I2C-Leitungen auf 3,3V-Logik halten).
- Öffne `Apps → GPIO → Displays → SSD1306 Test` zur automatischen I2C-Adresserkennung sowie für Diagnosen oder das Live-Uhr-+Statusboard.
- Teste Pixel und Layout mit Mustern (Weiß/Schwarz, Schachbrett, Linien, Rahmen, Farbzone, Seitenfüllung, Verlauf, Formen/Text) und 8-stufigem Hardware-Scrolling.
- Stelle Kontrast (`0`–`255`), Invertieren/Spiegeln/Power-Befehle oder Mono- vs. Gelbbalken-Modus ein; der Zustand wird unter `/ext/apps_data/ssd1306_test` gespeichert.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/martinbogo/ssd1306_test)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/ssd1306_test)
- [← Alle Pack-Apps](/de/apps/pack/)
