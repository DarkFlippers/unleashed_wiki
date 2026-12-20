---
title: "UHF Expansion"
description: "Lecteur d'inventaire RFID UHF via GPIO UART."
pack: extra
category: "GPIO"
appid: "uhf_expansion"
lastUpdated: false
original: ["https://github.com/mtoolstec/fz-uhf-expansion", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion"]
---
# UHF Expansion

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_expansion.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Lecteur d'inventaire RFID UHF via GPIO UART.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `UHF` |
| **Chemin SD** | `/ext/apps/GPIO/UHF/uhf_expansion.fap` |
| **Auteur** | MTools Tec |
| **Version** | `1.9` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/uhf_expansion) |

## Utilisation

- Connectez une carte d'extension UHF MTools à l'UART du Flipper (`TX` 13 / `RX` 14) ainsi qu'aux broches de contrôle `A7` (broche 2) et `C0` (broche 16).
- Ouvrez `Apps → GPIO → UHF → UHF Expansion` pour lancer des scans d'inventaire, filtrer des EPC, lire/écrire la mémoire des tags et choisir des régions (FCC, ETSI, CHN, personnalisé).
- Les bibliothèques de tags enregistrées sont stockées dans `/ext/apps_data/uhf_expansion/`.

## Notes du pack

Inventaire RFID UHF, lecture/écriture de la mémoire des tags, filtrage EPC, préréglages de région/fréquence (FCC, ETSI, CHN, personnalisé) et bibliothèque de tags enregistrés pour la carte d'extension MTools UHF.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/mtoolstec/fz-uhf-expansion)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/uhf_expansion)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/uhf_expansion)
- [← Toutes les applications des packs](/fr/apps/pack/)
