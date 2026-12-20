---
title: "Simultaneous UHF RFID Reader"
description: "Lecteur RFID UHF simultané compatible avec les lecteurs M6E Nano, M7E Hecto et série YRM1000. Lit jusqu'à 150 tags UHF par seconde [avec les lecteurs ThingMagic] !"
pack: extra
category: "GPIO"
appid: "simultaneous_rfid_reader"
lastUpdated: false
original: ["https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader"]
---
# Simultaneous UHF RFID Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/simultaneous_rfid_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Lecteur RFID UHF simultané compatible avec les lecteurs M6E Nano, M7E Hecto et série YRM1000. Lit jusqu'à 150 tags UHF par seconde [avec les lecteurs ThingMagic] !

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `UHF` |
| **Chemin SD** | `/ext/apps/GPIO/UHF/simultaneous_rfid_reader.fap` |
| **Auteur** | @RileyHaffner |
| **Version** | `1.1.2` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/simultaneous_rfid_reader) |

## Utilisation

- Connectez un lecteur UHF ThingMagic M6E Nano, M7E Hecto ou YRM1000 à l'UART du Flipper (`TX` 13 / `RX` 14) et au 5V (broche 1).
- Ouvrez `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, ajustez les options dans `Configure`, puis sélectionnez `Read` pour inventorier les tags.
- Utilisez `Saved` pour inspecter `Tag Data`, `Write`, `Lock`, `Kill`, `Rename` ou `Delete` des tags ; les EPC enregistrés sont stockés dans `/ext/apps_data/simultaneous_rfid_reader/`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Toutes les applications des packs](/fr/apps/pack/)
