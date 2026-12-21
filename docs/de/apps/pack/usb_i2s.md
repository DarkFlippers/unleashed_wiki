---
title: "USB I2S Audio"
description: "USB-Audio-Class-1-Soundkarte: Stereo 16 Bit bis 96 kHz / 24 Bit bis 48 kHz, I2S (SAI1) über GPIO-Header, optionaler MCLK."
pack: base
category: "USB"
appid: "usb_i2s"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_i2s", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s"]
---
# USB I2S Audio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_i2s.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Base-Pack</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

USB-Audio-Class-1-Soundkarte: Stereo 16 Bit bis 96 kHz / 24 Bit bis 48 kHz, I2S (SAI1) über GPIO-Header, optionaler MCLK.

| | |
|---|---|
| **Pack** | Base-Pack |
| **Kategorie** | USB |
| **SD-Pfad** | `/ext/apps/USB/usb_i2s.fap` |
| **Autor** | xMasterX(MMX) |
| **Version** | `1.0` |
| **Offizieller Katalog** | Nicht im offiziellen Katalog |

## Verwendung

<p class="ul-pack-manual-src">Bedienungshinweise zusammengefasst aus der <a href="https://github.com/xMasterX/flipper_i2s" target="_blank" rel="noopener">Originaldokumentation</a>.</p>

- Verbinde einen 3,3V-Philips-I2S-DAC: `pin 5` (`PB3`)→`BCK`, `pin 4` (`PA4`)→`LRCK`/`WS`, `pin 7` (`PC3`)→`DIN`, `pin 9` (`3V3`)→`VCC`, `pin 8`→`GND`.
- Für den Standardtakt `Internal` (ohne MCLK): verdrahte `PCM5102A` (`SCK`/`FMT`/`FLT`/`DEMP`→`GND`, `XSMT`→`3V3`) oder `MAX98357A` (`SD`→`VIN`); `TDA1541A` benötigt 16-Bit-Modus und externe Stromversorgung.
- Öffne `Apps → USB → USB I2S Audio`, konfiguriere `Clock` (`Internal`, MCLK-Ausgang oder externer Oszillator) und `Settings` und verbinde dann per USB (treiberloses UAC1).
- Streamt Stereo 16-Bit (`32–96 kHz`) oder 24-Bit (`32–48 kHz`); prüfe unter `Status` Abtastrate, Pufferfüllstand, Aussetzer, Host-Lautstärke/Mute und L/R-Pegel.

## Pack-Hinweise

USB-Audio-Class-1-Soundkarte für einen I2S-DAC am GPIO-Header – Stereo 16 Bit bis 96 kHz / 24 Bit bis 48 kHz, asynchrone Taktung mit Host-Lautstärke & Stummschaltung, wählbarer MCLK und integrierte Verkabelungsanleitung.

## Bezug & Installation

<div class="ul-pack-install-box">

Im **Standard**-Build und im <span class="ul-build-tag ul-build-e">e</span>-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) herunterladen und die App auf deine SD-Karte kopieren.

</div>

## Links

- [Upstream-Repository](https://github.com/xMasterX/flipper_i2s)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Alle Pack-Apps](/de/apps/pack/)
