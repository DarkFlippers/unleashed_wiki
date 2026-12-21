---
title: "[TEA5767] FM Radio"
description: "Stimmt und steuert ein externes TEA5767-I2C-UKW-Radioempfängermodul über den Flipper Zero."
pack: extra
category: "GPIO"
appid: "fmradio_controller"
lastUpdated: false
original: ["https://coolshrimp/flipperzero-firmware-wPlugins/", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller"]
---
# [TEA5767] FM Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmradio_controller.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Stimmt und steuert ein externes TEA5767-I2C-UKW-Radioempfängermodul über den Flipper Zero.

![[TEA5767] FM Radio-Screenshot auf dem Flipper Zero](/pack/screens/fmradio_controller.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/fmradio_controller.fap` |
| **Autor** | coolshrimp |
| **Version** | `0.8` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/hangman) |

## Verwendung

- Verbinde ein externes TEA5767-UKW-Radiomodul mit den I2C-Pins des Flippers (`C0` SCL / `C1` SDA).
- Öffne `Apps → GPIO → [TEA5767] FM Radio`, stelle `Freq (MHz)` und `Volume` unter `Config` ein und wähle dann `Listen Now`.
- Suche mit `Left`/`Right` ab- oder aufwärts, wechsle Presets mit `Up`/`Down` und schalte mit `OK` stumm.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://coolshrimp/flipperzero-firmware-wPlugins/)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fm_radio_controller)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/hangman)
- [← Alle Pack-Apps](/de/apps/pack/)
