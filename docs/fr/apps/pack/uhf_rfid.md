---
title: "[YRM100] UHF RFID"
description: "Exploite le module YRM100 pour activer les fonctionnalités RFID UHF."
pack: extra
category: "GPIO"
appid: "uhf_rfid"
lastUpdated: false
original: ["https://github.com/frux-c/uhf_rfid", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid"]
---
# [YRM100] UHF RFID

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Exploite le module YRM100 pour activer les fonctionnalités RFID UHF.

![Capture d'écran de [YRM100] UHF RFID sur Flipper Zero](/pack/screens/uhf_rfid.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `UHF` |
| **Chemin SD** | `/ext/apps/GPIO/UHF/uhf_rfid.fap` |
| **Auteur** | @frux-c |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/uhf_rfid) |

## Utilisation

- Connectez un module RFID UHF YRM100 à l'UART du Flipper (`TX` 13 / `RX` 14), au 5V (broche 1) et à `A7` (broche 2).
- Ouvrez `Apps → GPIO → UHF → [YRM100] UHF RFID` et choisissez `Read Tag` ou `Saved` pour inspecter les banques EPC, TID et USER.
- Utilisez `Write` (`Write EPC`, `Write User`, etc.) et réglez `Baudrate`, `Power(DBM)` et `Region` dans les paramètres du module.

## Notes du pack

En cours de développement (WIP) -> (+ icône ajoutée par @xMasterX).

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/frux-c/uhf_rfid)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/uhf_rfid)
- [← Toutes les applications des packs](/fr/apps/pack/)
