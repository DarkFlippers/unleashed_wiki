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

![Snimka zaslona aplikacije [GPIO] i2c Tools na Flipper Zero](/pack/screens/i2ctools.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/i2ctools.fap` |
| **Autor** | @NaejEL |
| **Verzija** | `1.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/i2ctools) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/NaejEL/flipperzero-i2ctools" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite svoj `3.3V` I2C uređaj na `C0` (`SCL`, pin 16), `C1` (`SDA`, pin 15) i `GND`; koristite I2C izolator poput `ISO1541` ako niste sigurni u logički napon ciljnog uređaja.
- Otvorite `Apps → GPIO → [GPIO] i2c Tools` za pokretanje alata `Scanner` (pronalaženje adresa uređaja), `Sender` (slanje naredbi i čitanje odgovora) ili prisluškivanje prometa na sabirnici.

## Napomene paketa

C0 -> SCL / C1 -> SDA / GND -> GND.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/NaejEL/flipperzero-i2ctools)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_i2ctools)
- [Flipper Lab katalog](https://lab.flipper.net/apps/i2ctools)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
