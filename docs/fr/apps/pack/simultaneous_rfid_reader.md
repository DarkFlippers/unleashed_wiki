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

![Capture d'écran de Simultaneous UHF RFID Reader sur Flipper Zero](/pack/screens/simultaneous_rfid_reader.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez un lecteur UHF M6E Nano, M7E Hecto ou YRM1000 à l'UART du Flipper (`TX` broche 13 / `RX` broche 14) et au `5V` (`pin 1`).
- Ouvrez `Apps → GPIO → UHF → Simultaneous UHF RFID Reader`, ajustez `Configure` et lancez `Read` (les M6E/M7E lisent jusqu'à 150 tags/s et font défiler plusieurs tags).
- Inspectez les banques EPC, TID, User et Reserved défilables, ou gérez vos tags dans `Saved` (`Tag Data`, `Write`, `Lock`, `Kill`, `Rename`, `Delete`).
- Les tags enregistrés sont stockés dans `/ext/apps_data/simultaneous_rfid_reader/` ; l'écriture TID échoue sur les tags verrouillés, et lock/kill sont limités sur M6E/M7E.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/haffnerriley/Simultaneous-UHF-RFID-FlipperZero)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/simultaneous_rfid_reader)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/simultaneous_rfid_reader)
- [← Toutes les applications des packs](/fr/apps/pack/)
