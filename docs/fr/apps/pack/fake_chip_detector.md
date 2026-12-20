---
title: "Fake Chip Detector"
description: "Vérifie si un capteur I2C correspond réellement à la puce annoncée avant de le souder."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Vérifie si un capteur I2C correspond réellement à la puce annoncée avant de le souder.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Programmers` |
| **Chemin SD** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Auteur** | hleserg |
| **Version** | `0.13` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Branchez votre capteur I2C (masse en premier, 3,3 V uniquement) : broche 8 → GND, broche 9 → 3V3, broche 15 → SDA, broche 16 → SCL.
- Ouvrez `Apps → GPIO → Programmers → Fake Chip Detector` et sélectionnez `Scan I2C bus` ou `Scan 1-Wire` (voir `How to wire` pour le guidage).
- Utilisez `Live tests`, `UART self-test` et `Settings` pour configurer la vitesse de sondage, les notifications et la journalisation automatique.

## Notes du pack

Lit le registre d'identifiant d'usine d'un capteur I2C pour déterminer s'il s'agit vraiment de la puce vendue.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/hleserg/flipper-fake-chip-detector)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Toutes les applications des packs](/fr/apps/pack/)
