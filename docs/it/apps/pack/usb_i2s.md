---
title: "USB I2S Audio"
description: "Scheda audio USB Audio Class 1: stereo 16 bit fino a 96 kHz / 24 bit fino a 48 kHz, I2S (SAI1) su header GPIO, MCLK opzionale."
pack: base
category: "USB"
appid: "usb_i2s"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_i2s", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s"]
---
# USB I2S Audio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_i2s.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Scheda audio USB Audio Class 1: stereo 16 bit fino a 96 kHz / 24 bit fino a 48 kHz, I2S (SAI1) su header GPIO, MCLK opzionale.

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | USB |
| **Percorso SD** | `/ext/apps/USB/usb_i2s.fap` |
| **Autore** | xMasterX(MMX) |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Apri `Apps → USB → USB I2S Audio` e controlla `Wiring` per collegare un DAC I2S esterno (e MCLK opzionale) al connettore GPIO.
- Configura `Clock` e `Settings`, poi collega Flipper a un host via USB per lo streaming audio a 16 bit/96 kHz o 24 bit/48 kHz.
- Monitora frequenza di campionamento attiva, volume dell'host e stato mute dalla vista `Status`.

## Note del pacchetto

Scheda audio USB Audio Class 1 verso un DAC I2S sull'header GPIO: stereo 16 bit fino a 96 kHz / 24 bit fino a 48 kHz, clock asincrono con volume e mute dall'host, MCLK selezionabile e guida ai collegamenti integrata.

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/xMasterX/flipper_i2s)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
