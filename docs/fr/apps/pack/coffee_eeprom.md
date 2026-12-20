---
title: "Coffee EEPROM"
description: "Lit et modifie les puces mémoire EEPROM des machines à café et expresso compatibles via GPIO."
pack: extra
category: "GPIO"
appid: "coffee_eeprom"
lastUpdated: false
original: ["https://github.com/wh00hw/Coffee-EEPROM-FAP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom"]
---
# Coffee EEPROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coffee_eeprom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Lit et modifie les puces mémoire EEPROM des machines à café et expresso compatibles via GPIO.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Programmers` |
| **Chemin SD** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Auteur** | wh00hw |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Reliez la puce EEPROM de la machine à café cible aux broches I2C du Flipper (`C0` SCL / `C1` SDA).
- Ouvrez `Apps → GPIO → Programmers → Coffee EEPROM` pour lire, modifier et réécrire le contenu de la puce.
- Les dumps `.bin` de l'EEPROM sont enregistrés dans `/ext/apps_data/coffee_eeprom/Dump`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Toutes les applications des packs](/fr/apps/pack/)
