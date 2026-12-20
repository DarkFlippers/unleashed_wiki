---
title: "[GPIO] i2c Tools"
description: "Skup I2C alata za Flipper Zero."
pack: base
category: "GPIO"
appid: "i2ctools"
lastUpdated: false
original: ["https://github.com/NaejEL/flipperzero-i2ctools", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools"]
---
# [GPIO] i2c Tools

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/i2ctools.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Skup I2C alata za Flipper Zero.

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/i2ctools.fap` |
| **Autor** | @NaejEL |
| **Verzija** | `1.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/i2ctools) |

## Kako koristiti

- Spojite svoj 3.3V I2C uređaj na `C0` (`SCL`, pin 16), `C1` (`SDA`, pin 15) i `GND`; upotrijebite I2C izolator ako niste sigurni u naponske razine.
- Otvorite `Apps → GPIO → [GPIO] i2c Tools` za skeniranje adresa, prisluškivanje prometa sabirnice ili pregled povezanih I2C uređaja.

## Napomene paketa

C0 -> SCL / C1 -> SDA / GND -> GND.

## Kako preuzeti

Predinstalirano u zadanoj Unleashed inačici i e inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/NaejEL/flipperzero-i2ctools)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Flipper Lab katalog](https://lab.flipper.net/apps/i2ctools)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
