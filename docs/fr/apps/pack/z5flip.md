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

![Capture d'écran de Z5Flip sur Flipper Zero](/pack/screens/z5flip.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Tobirg/z5flip" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Débranchez l'alimentation 12 V du Z-5R et câblez son connecteur cavalier 2×4 : `2` (`SDA`)→`C1` (`pin 15`), `6` (`SCL`)→`C0` (`pin 16`), `5` (alimentation EEPROM)→`5V` (`pin 1`), `7`/`8`→`GND` (`pin 18`) ; laissez la broche `1` déconnectée.
- Ouvrez `Apps → GPIO → Programmers → Z5Flip` (`Info / connection` affiche le câblage) et lancez `Read: controller / file` (sauvegarde auto `controller_last.bin` ou charge un `.bin` de 4/8 Ko depuis `/ext/apps_data/z5flip/`).
- Dans `Base`, utilisez `Add key` (Normal/Master/Blocking/Inactive via iButton DS1990, RFID EM4100/H10301, `.ibtn`/`.rfid` ou 12 chiffres hex) et `Set open time`.
- Utilisez `Edit keys list` pour filtrer, changer les types, supprimer ou exporter vers `/ext/ibutton/` et `/ext/lfrfid/`, puis `Save to: controller / file / both` (vérifié avec invite de sauvegarde) ou `Erase controller`.

## Notes du pack

Lit, modifie et écrit les bases de clés des contrôleurs d'accès IronLogic Z-5R directement en I2C EEPROM (24C64/24C32), import/export BaseZ5R `.bin` et export de clés `.ibtn`/`.rfid`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Tobirg/z5flip)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/z5flip)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/z5flip)
- [← Toutes les applications des packs](/fr/apps/pack/)
