---
title: "Hotspot Arcade"
description: "Startet einen Offline-Mehrspieler-Spiele-Hotspot auf einem ESP32-WLAN-Board (offizielles S2-Dev-Board, WROOM oder C5)."
pack: extra
category: "GPIO"
appid: "hotspot_arcade"
lastUpdated: false
original: ["https://github.com/tarikbc/hotspot-arcade", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade"]
---
# Hotspot Arcade

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hotspot_arcade.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Startet einen Offline-Mehrspieler-Spiele-Hotspot auf einem ESP32-WLAN-Board (offizielles S2-Dev-Board, WROOM oder C5).

![Hotspot Arcade-Screenshot auf dem Flipper Zero](/pack/screens/hotspot_arcade.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP32` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP32/hotspot_arcade.fap` |
| **Autor** | Tarik Caramanico |
| **Version** | `1.10.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/hotspot_arcade) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/tarikbc/hotspot-arcade" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde ein unterstütztes ESP32-Board (offizielles WiFi Dev Board `ESP32-S2`, `ESP32 WROOM` oder `ESP32-C5`) mit UART (`TX` 13 / `RX` 14) und `5V` (Pin 1).
- Öffne `Apps → GPIO → ESP32 → Hotspot Arcade`, wähle dein Board-Modell und starte den offenen WLAN-AP; Smartphones in der Nähe treten per Captive Portal im Browser ohne Internet oder App-Installation bei.
- Der Flipper steuert Lobby/Punktetafel, während der ESP32 20 Smartphone-Spiele hostet (`Trivia` aus SD-Paketen, `Would You Rather`, `Word Scramble`, `Spectrum`, `Kiss Marry Kill`, `Secrets`) inklusive Emoji-Avataren und Reaktionen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/tarikbc/hotspot-arcade)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/hotspot_arcade)
- [← Alle Pack-Apps](/de/apps/pack/)
