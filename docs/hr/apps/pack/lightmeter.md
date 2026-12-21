---
title: "Lightmeter"
description: "Svjetlomjer za fotografiju."
pack: base
category: "GPIO"
appid: "lightmeter"
lastUpdated: false
original: ["https://github.com/oleksiikutuzov/flipperzero-lightmeter", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter"]
---
# Lightmeter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lightmeter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Svjetlomjer za fotografiju.

![Snimka zaslona aplikacije Lightmeter na Flipper Zero](/pack/screens/lightmeter.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `Sensors` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Sensors/lightmeter.fap` |
| **Autor** | Oleksii Kutuzov |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/lightmeter) |

## Kako koristiti

- Spojite I2C senzor svjetla BH1750 ili MAX44009 na `3.3V`, `GND`, `C0` (`SCL`) i `C1` (`SDA`) (provjerite putem `Help and Pinout`).
- Otvorite `Apps → GPIO → Sensors → Lightmeter` i odaberite `Sensor`, `I2C address` i `Resolution`.
- Prilagodite `ISO`, `ND factor` i `Diffusion dome` za očitanja ekspozicije ili uključite `Lux meter only` za sirovi prikaz luksa.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/oleksiikutuzov/flipperzero-lightmeter)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/lightmeter)
- [Flipper Lab katalog](https://lab.flipper.net/apps/lightmeter)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
