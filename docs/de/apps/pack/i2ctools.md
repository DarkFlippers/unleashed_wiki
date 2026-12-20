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

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | GPIO |
| **SD-Pfad** | `/ext/apps/GPIO/i2ctools.fap` |
| **Autor** | @NaejEL |
| **Version** | `1.1` |
| **Offizieller Katalog** | [Veröffentlicht vom Autor](https://lab.flipper.net/apps/i2ctools) |

## Verwendung

- Verbinde dein 3,3V-I2C-Zielgerät mit `C0` (`SCL`, Pin 16), `C1` (`SDA`, Pin 15) und `GND`; verwende bei unklaren Spannungspegeln einen I2C-Isolator.
- Öffne `Apps → GPIO → [GPIO] i2c Tools`, um Adressen zu scannen, den Bus-Verkehr mitzuschneiden oder angeschlossene I2C-Geräte zu prüfen.

## Pack-Hinweise

C0 -> SCL / C1 -> SDA / GND -> GND.

## Bezug & Installation

Im Standard-Build und im e-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/NaejEL/flipperzero-i2ctools)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Flipper Lab Katalog](https://lab.flipper.net/apps/i2ctools)
- [← Alle Pack-Apps](/de/apps/pack/)
