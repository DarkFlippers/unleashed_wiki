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

- Ouvrez `Apps → USB → USB I2S Audio` et consultez `Wiring` pour connecter un DAC I2S externe (et une horloge MCLK en option) au connecteur GPIO.
- Configurez `Clock` et `Settings`, puis branchez le Flipper en USB à un hôte pour diffuser de l'audio en 16 bits/96 kHz ou 24 bits/48 kHz.
- Surveillez la fréquence active, le volume hôte et l'état muet depuis la vue `Status`.

## Notes du pack

Carte son USB Audio Class 1 vers un DAC I2S sur le connecteur GPIO : stéréo 16 bits jusqu'à 96 kHz / 24 bits jusqu'à 48 kHz, horloge asynchrone avec volume et sourdine hôte, MCLK sélectionnable et guide de câblage intégré.

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/xMasterX/flipper_i2s)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/usb_i2s)
- [← Toutes les applications des packs](/fr/apps/pack/)
