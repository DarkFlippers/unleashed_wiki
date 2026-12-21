---
title: "[SPI] Terminal"
description: "Terminal-Anwendung für die SPI-Schnittstelle."
pack: extra
category: "GPIO"
appid: "flipper_spi_terminal"
lastUpdated: false
original: ["https://github.com/janwiesemann/flipper-spi-terminal", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal"]
---
# [SPI] Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_spi_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Extra-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Terminal-Anwendung für die SPI-Schnittstelle.

![[SPI] Terminal-Screenshot auf dem Flipper Zero](/pack/screens/flipper_spi_terminal.png)

| | |
|---|---|
| **Pack** | Extra-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/flipper_spi_terminal.fap` |
| **Autor** | Jan Wiesemann |
| **Version** | `0.4` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/flipper_spi_terminal) |

## Verwendung

- Verbinde dein SPI-Zielgerät mit Flipper-GPIO: `A7` (MOSI), `A6` (MISO), `B3` (SCK) und `A4` (CS).
- Öffne `Apps → GPIO → [SPI] Terminal`, um SPI-Datenverkehr zu senden und zu prüfen; drücke `OK` für die Hilfe auf dem Display.
- Die zuletzt genutzten Terminal-Einstellungen werden automatisch unter `/ext/apps_data/flipper_spi_terminal` gespeichert.

## Bezug & Installation

<div class="ul-pack-install-box">

Im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Um sie zu einem **Standard**- oder <span class="ul-build-tag ul-build-c">c</span>-Build hinzuzufügen, das Extra-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/janwiesemann/flipper-spi-terminal)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/spi_terminal)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/flipper_spi_terminal)
- [← Alle Pack-Apps](/de/apps/pack/)
