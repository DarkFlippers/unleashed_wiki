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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/xMasterX/flipper_i2s" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un DAC I2S Philips a 3.3V: `pin 5` (`PB3`)→`BCK`, `pin 4` (`PA4`)→`LRCK`/`WS`, `pin 7` (`PC3`)→`DIN`, `pin 9` (`3V3`)→`VCC`, `pin 8`→`GND`.
- Per il clock predefinito `Internal` (senza MCLK): collega `PCM5102A` (`SCK`/`FMT`/`FLT`/`DEMP`→`GND`, `XSMT`→`3V3`) o `MAX98357A` (`SD`→`VIN`); `TDA1541A` richiede modalità 16 bit e alimentazione esterna.
- Apri `Apps → USB → USB I2S Audio`, configura `Clock` (`Internal`, uscita MCLK o oscillatore esterno) e `Settings`, poi collega via USB (UAC1 senza driver).
- Trasmette audio stereo a 16 bit (`32–96 kHz`) o 24 bit (`32–48 kHz`); controlla `Status` per frequenza di campionamento, riempimento buffer, dropout, volume/muto host e indicatori L/R.

## Note del pacchetto

Scheda audio USB Audio Class 1 verso un DAC I2S sull'header GPIO: stereo 16 bit fino a 96 kHz / 24 bit fino a 48 kHz, clock asincrono con volume e mute dall'host, MCLK selezionabile e guida ai collegamenti integrata.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/xMasterX/flipper_i2s)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
