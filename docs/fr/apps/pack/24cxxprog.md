---
title: "24Cxx Programmer"
description: "Programmateur EEPROM 24Cxx via I2C avec fonctions de lecture, écriture, effacement et sauvegarde/restauration."
pack: extra
category: "GPIO"
appid: "24cxxprog"
lastUpdated: false
original: ["https://github.com/kamylwnb/24cxxprog", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog"]
---
# 24Cxx Programmer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/24cxxprog.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Programmateur EEPROM 24Cxx via I2C avec fonctions de lecture, écriture, effacement et sauvegarde/restauration.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Programmers` |
| **Chemin SD** | `/ext/apps/GPIO/Programmers/24cxxprog.fap` |
| **Auteur** | @Dr.Mosfet |
| **Version** | `2.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/24cxxprog) |

## Utilisation

- Branchez une puce EEPROM I2C 24Cxx sur les broches `C0` (`SCL`), `C1` (`SDA`), `3.3V` et `GND` du Flipper.
- Ouvrez `Apps → GPIO → Programmers → 24Cxx Programmer` pour lire, écrire, effacer, sauvegarder ou restaurer des fichiers `.bin` et `.rom` dans `/ext/24cxxprog`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/kamylwnb/24cxxprog)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/24cxxprog)
- [← Toutes les applications des packs](/fr/apps/pack/)
