---
title: "USB I2S Audio"
description: "USB Audio Class 1 zvučna kartica: stereo 16-bit do 96 kHz / 24-bit do 48 kHz, I2S (SAI1) na GPIO konektoru, opcionalni MCLK."
pack: base
category: "USB"
appid: "usb_i2s"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_i2s", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s"]
---
# USB I2S Audio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_i2s.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

USB Audio Class 1 zvučna kartica: stereo 16-bit do 96 kHz / 24-bit do 48 kHz, I2S (SAI1) na GPIO konektoru, opcionalni MCLK.

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | USB |
| **Putanja na SD kartici** | `/ext/apps/USB/usb_i2s.fap` |
| **Autor** | xMasterX(MMX) |
| **Verzija** | `1.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/xMasterX/flipper_i2s" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite 3.3V Philips I2S DAC: `pin 5` (`PB3`)→`BCK`, `pin 4` (`PA4`)→`LRCK`/`WS`, `pin 7` (`PC3`)→`DIN`, `pin 9` (`3V3`)→`VCC`, `pin 8`→`GND`.
- Za zadani takt `Internal` (bez MCLK-a): spojite `PCM5102A` (`SCK`/`FMT`/`FLT`/`DEMP`→`GND`, `XSMT`→`3V3`) ili `MAX98357A` (`SD`→`VIN`); `TDA1541A` zahtijeva 16-bitni način i vanjsko napajanje.
- Otvorite `Apps → USB → USB I2S Audio`, konfigurirajte `Clock` (`Internal`, MCLK izlaz ili vanjski oscilator) i `Settings`, zatim spojite putem USB-a (UAC1 bez upravljačkih programa).
- Struji stereo 16-bitni (`32–96 kHz`) ili 24-bitni (`32–48 kHz`) zvuk; provjerite `Status` za stopu uzorkovanja, popunjenost međuspremnika, prekide, glasnoću/utišavanje računala i L/R mjerače.

## Napomene paketa

USB Audio Class 1 zvučna kartica za I2S DAC na GPIO konektoru — stereo 16-bit do 96 kHz / 24-bit do 48 kHz, asinkroni takt s kontrolom glasnoće i utišavanja s računala, odabir MCLK signala i ugrađeni vodič za spajanje.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/xMasterX/flipper_i2s)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
