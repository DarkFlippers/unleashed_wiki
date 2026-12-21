---
title: "IFTTT Btn"
description: "Löst IFTTT-Webhooks über WLAN mit einem externen, über GPIO angeschlossenen ESP8266-Board aus."
pack: extra
category: "GPIO"
appid: "esp8266_ifttt_virtual_button"
lastUpdated: false
original: ["https://github.com/bolknote/Flipper-Zero-Hangman-Game", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt"]
---
# IFTTT Btn

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esp8266_ifttt_virtual_button.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO / ESP8266</span>
</div>

Löst IFTTT-Webhooks über WLAN mit einem externen, über GPIO angeschlossenen ESP8266-Board aus.

![IFTTT Btn-Screenshot auf dem Flipper Zero](/pack/screens/esp8266_ifttt_virtual_button.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **Unterordner** | `ESP8266` |
| **SD-Pfad** | `/ext/apps/GPIO/ESP8266/esp8266_ifttt_virtual_button.fap` |
| **Autor** | bolknote |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/hangman) |

## Verwendung

- Verbinde ein ESP8266-Board mit Flipper-UART (`TX` 13 / `RX` 14) und trage Zugangsdaten in `/ext/apps_data/ifttt/config/config.settings` ein.
- Öffne `Apps → GPIO → ESP8266 → IFTTT Btn` und wähle `Send IFTTT command`, um deinen Webhook auszulösen.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/bolknote/Flipper-Zero-Hangman-Game)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ifttt)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/hangman)
- [← Alle Pack-Apps](/de/apps/pack/)
