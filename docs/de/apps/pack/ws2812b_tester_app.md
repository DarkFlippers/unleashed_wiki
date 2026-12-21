---
title: "[WS2812B] LED Tester"
description: "WS2812B-LED-Tester-App zum Überprüfen der korrekten Funktion von WS2812B-LEDs."
pack: extra
category: "GPIO"
appid: "ws2812b_tester_app"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester"]
---
# [WS2812B] LED Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ws2812b_tester_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

WS2812B-LED-Tester-App zum Überprüfen der korrekten Funktion von WS2812B-LEDs.

![[WS2812B] LED Tester-Screenshot auf dem Flipper Zero](/pack/screens/ws2812b_tester_app.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `Testers` |
| **SD-Pfad** | `/ext/apps/GPIO/Testers/ws2812b_tester_app.fap` |
| **Autor** | jamisonderek |
| **Offizieller Katalog** | [Veröffentlicht von UFW](https://lab.flipper.net/apps/ws2812b_tester_app) |

## Verwendung

- Verbinde die WS2812B-Datenleitung mit einem unterstützten GPIO-Pin (`A4`, `A6`, `A7`, `B2`, `B3` oder `C3`) und beachte die Stromgrenzen (3V3 max. 1200 mA, 5V Pin 1 max. 1000 mA).
- Öffne `Apps → GPIO → Testers → [WS2812B] LED Tester` und wähle `Test WS2812B`.
- Stelle `LED Pin`, `LED Count`, `LED Pattern` und `LED Brightness` ein und aktiviere `+5V pin` nur, wenn die LEDs über Pin 1 versorgt werden.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/ws2812b_tester_app)
- [← Alle Pack-Apps](/de/apps/pack/)
