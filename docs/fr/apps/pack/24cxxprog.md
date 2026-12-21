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

![Capture d'écran de 24Cxx Programmer sur Flipper Zero](/pack/screens/24cxxprog.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/kamylwnb/24cxxprog" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez une puce EEPROM I2C 24Cxx sur les broches du Flipper `C0` (`SCL`), `C1` (`SDA`), `3.3V` et `GND`.
- Ouvrez `Apps → GPIO → Programmers → 24Cxx Programmer` pour lire (visionneuse hexadécimale défilable), écrire à des adresses précises ou effacer par octet, par page ou toute la puce.
- Extrayez ou restaurez des sauvegardes `.bin` et `.rom` dans `/ext/24cxxprog` avec suivi de progression en direct.
- Configurez l'adresse I2C (`0x50`–`0x57`), la taille mémoire auto/manuelle (`1KB`–`64KB`+) et la taille de page (`8`–`256` octets) ; les réglages sont conservés d'un lancement à l'autre.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/kamylwnb/24cxxprog)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/24cxxprog)
- [← Toutes les applications des packs](/fr/apps/pack/)
