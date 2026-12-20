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

- Otvorite `Apps → USB → USB I2S Audio` i provjerite `Wiring` za spajanje vanjskog I2S DAC-a (i opcijskog MCLK-a) na GPIO konektor.
- Konfigurirajte `Clock` i `Settings`, zatim spojite Flipper na računalo putem USB-a za prijenos 16-bit/96 kHz ili 24-bit/48 kHz zvuka.
- Pratite aktivnu brzinu uzorkovanja, glasnoću računala i stanje utišavanja u prikazu `Status`.

## Napomene paketa

USB Audio Class 1 zvučna kartica za I2S DAC na GPIO konektoru — stereo 16-bit do 96 kHz / 24-bit do 48 kHz, asinkroni takt s kontrolom glasnoće i utišavanja s računala, odabir MCLK signala i ugrađeni vodič za spajanje.

## Kako preuzeti

Predinstalirano u zadanoj Unleashed inačici i e inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja xMasterX/all-the-plugins i kopirajte aplikaciju na svoju SD karticu.

## Poveznice

- [Izvorni repozitorij](https://github.com/xMasterX/flipper_i2s)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
