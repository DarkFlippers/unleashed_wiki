---
title: "USB I2S Audio"
description: "Carte son USB Audio Class 1 : stéréo 16 bits jusqu'à 96 kHz / 24 bits jusqu'à 48 kHz, I2S (SAI1) sur le connecteur GPIO, MCLK optionnelle."
pack: base
category: "USB"
appid: "usb_i2s"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_i2s", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s"]
---
# USB I2S Audio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/usb_i2s.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Carte son USB Audio Class 1 : stéréo 16 bits jusqu'à 96 kHz / 24 bits jusqu'à 48 kHz, I2S (SAI1) sur le connecteur GPIO, MCLK optionnelle.

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | USB |
| **Chemin SD** | `/ext/apps/USB/usb_i2s.fap` |
| **Auteur** | xMasterX(MMX) |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/xMasterX/flipper_i2s" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un DAC I2S Philips 3,3 V : `pin 5` (`PB3`)→`BCK`, `pin 4` (`PA4`)→`LRCK`/`WS`, `pin 7` (`PC3`)→`DIN`, `pin 9` (`3V3`)→`VCC`, `pin 8`→`GND`.
- Pour l'horloge `Internal` par défaut (sans MCLK) : câblez `PCM5102A` (`SCK`/`FMT`/`FLT`/`DEMP`→`GND`, `XSMT`→`3V3`) ou `MAX98357A` (`SD`→`VIN`) ; `TDA1541A` nécessite le mode 16 bits et une alimentation externe.
- Ouvrez `Apps → USB → USB I2S Audio`, configurez `Clock` (`Internal`, sortie MCLK ou oscillateur externe) et `Settings`, puis connectez en USB (UAC1 sans pilote).
- Diffuse en stéréo 16 bits (`32–96 kHz`) ou 24 bits (`32–48 kHz`) ; vérifiez dans `Status` la fréquence d'échantillonnage, le remplissage tampon, les coupures, le volume/muet hôte et les vu-mètres G/D.

## Notes du pack

Carte son USB Audio Class 1 vers un DAC I2S sur le connecteur GPIO : stéréo 16 bits jusqu'à 96 kHz / 24 bits jusqu'à 48 kHz, horloge asynchrone avec volume et sourdine hôte, MCLK sélectionnable et guide de câblage intégré.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/xMasterX/flipper_i2s)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Toutes les applications des packs](/fr/apps/pack/)
