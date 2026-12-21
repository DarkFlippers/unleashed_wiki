---
title: "[GPIO] i2c Tools"
description: "Originallink – Sammlung von I2C-Werkzeugen für den Flipper Zero."
pack: base
category: "GPIO"
appid: "i2ctools"
lastUpdated: false
original: ["https://github.com/NaejEL/flipperzero-i2ctools", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools"]
---
# [GPIO] i2c Tools

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/i2ctools.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Originallink – Sammlung von I2C-Werkzeugen für den Flipper Zero.

![[GPIO] i2c Tools-Screenshot auf dem Flipper Zero](/pack/screens/i2ctools.png)

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/i2ctools.fap` |
| **Autor** | @NaejEL |
| **Version** | `1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/i2ctools) |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/NaejEL/flipperzero-i2ctools" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde dein `3.3V`-I2C-Zielgerät mit `C0` (`SCL`, Pin 16), `C1` (`SDA`, Pin 15) und `GND`; nutze bei unklarem Ziel-Logikpegel einen I2C-Isolator wie `ISO1541`.
- Öffne `Apps → GPIO → [GPIO] i2c Tools`, um `Scanner` (Peripherieadressen finden), `Sender` (Befehle senden und Antworten lesen) oder den Bus-Sniffer auszuführen.

## Pack-Hinweise

C0 -> SCL / C1 -> SDA / GND -> GND.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/NaejEL/flipperzero-i2ctools)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/i2ctools)
- [← Alle Pack-Apps](/de/apps/pack/)
