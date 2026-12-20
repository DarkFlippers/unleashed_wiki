---
title: "Z5Flip"
description: "Z5Flip : éditeur de base de clés IronLogic Z-5R."
pack: extra
category: "GPIO"
appid: "z5flip"
lastUpdated: false
original: ["https://github.com/Tobirg/z5flip", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip"]
---
# Z5Flip

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/z5flip.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Z5Flip : éditeur de base de clés IronLogic Z-5R.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Programmers` |
| **Chemin SD** | `/ext/apps/GPIO/Programmers/z5flip.fap` |
| **Auteur** | Tobirg |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/z5flip) |

## Utilisation

- Branchez une EEPROM I2C IronLogic Z-5R (24C64/24C32) aux broches `C0` (broche 16, SCL) et `C1` (broche 15, SDA) du Flipper.
- Ouvrez `Apps → GPIO → Programmers → Z5Flip` pour lire, modifier, marquer, supprimer et écrire des entrées dans la base de clés.
- Importez/exportez des fichiers BaseZ5R `.bin` dans `/ext/apps_data/z5flip`, ou exportez des clés aux formats `.ibtn` (`/ext/ibutton`) et `.rfid` (`/ext/lfrfid`).

## Notes du pack

Lit, modifie et écrit les bases de clés des contrôleurs d'accès IronLogic Z-5R directement en I2C EEPROM (24C64/24C32), import/export BaseZ5R `.bin` et export de clés `.ibtn`/`.rfid`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/Tobirg/z5flip)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/z5flip)
- [← Toutes les applications des packs](/fr/apps/pack/)
