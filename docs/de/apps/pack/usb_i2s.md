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

- Öffne `Apps → USB → USB I2S Audio` und prüfe `Wiring`, um einen externen I2S-DAC (und optional MCLK) an die GPIO-Leiste anzuschließen.
- Konfiguriere `Clock` und `Settings` und verbinde den Flipper per USB mit dem Host, um 16-Bit/96-kHz- oder 24-Bit/48-kHz-Audio zu streamen.
- Überwache aktive Abtastrate, Host-Lautstärke und Stummschaltung in der `Status`-Ansicht.

## Pack-Hinweise

USB-Audio-Class-1-Soundkarte für einen I2S-DAC am GPIO-Header – Stereo 16 Bit bis 96 kHz / 24 Bit bis 48 kHz, asynchrone Taktung mit Host-Lautstärke & Stummschaltung, wählbarer MCLK und integrierte Verkabelungsanleitung.

## Bezug & Installation

Im Standard-Build und im e-Build von Unleashed vorinstalliert. Zur separaten Installation das Base-Pack aus den Releases von xMasterX/all-the-plugins herunterladen und die App auf deine SD-Karte kopieren.

## Links

- [Upstream-Repository](https://github.com/xMasterX/flipper_i2s)
- [Pack-Quelle (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Alle Pack-Apps](/de/apps/pack/)
