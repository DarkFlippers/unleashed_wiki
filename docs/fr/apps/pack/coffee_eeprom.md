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

![Capture d'écran de Coffee EEPROM sur Flipper Zero](/pack/screens/coffee_eeprom.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Programmers` |
| **Chemin SD** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Auteur** | wh00hw |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/wh00hw/Coffee-EEPROM-FAP" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez l'EEPROM de la machine à café au GPIO du Flipper : `SDA` → broche 15 (`C1`), `SCL` → broche 16 (`C0`), `VCC` (`3.3V`) → broche 9, `GND` → broche 18, avec deux résistances de pull-up de `4.7kΩ` (`SDA`→`VCC` et `SCL`→`VCC`).
- Ouvrez `Apps → GPIO → Programmers → Coffee EEPROM` pour lire le solde de crédit actuel au chargement.
- Commandes : appuyez sur `Left` pour charger un dump `.bin` depuis le stockage, `Right` pour sauvegarder un dump `.bin` dans `/ext/apps_data/coffee_eeprom/Dump`, et maintenez `OK` pour entrer en mode édition du crédit.
- En mode édition du crédit, utilisez `Left`/`Right` pour déplacer le curseur de chiffre et `Up`/`Down` pour régler la valeur (`0.01` à `655.35`).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Toutes les applications des packs](/fr/apps/pack/)
