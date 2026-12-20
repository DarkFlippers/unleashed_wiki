---
title: "SH1106 Test"
description: "Outil de diagnostic pour écrans OLED I2C SH1106 128x64."
pack: extra
category: "GPIO"
appid: "gbhobbytech_sh1106_test"
lastUpdated: false
original: ["https://github.com/gbhobbytech/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test"]
---
# SH1106 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_sh1106_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Outil de diagnostic pour écrans OLED I2C SH1106 128x64.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Displays` |
| **Chemin SD** | `/ext/apps/GPIO/Displays/gbhobbytech_sh1106_test.fap` |
| **Auteur** | gbhobbytech |
| **Version** | `0.5` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/gbhobbytech_sh1106_test) |

## Utilisation

- Connectez un écran OLED I2C SH1106 128×64 aux broches I2C du Flipper (`C0` SCL / `C1` SDA).
- Ouvrez `Apps → GPIO → Displays → SH1106 Test` pour lancer le scanner I2C, les mires de test, le benchmark FPS, le tableau horloge/statut et les démos de défilement.
- L'état sauvegardé est stocké dans `/ext/apps_data/gbhobbytech_sh1106_test`.

## Notes du pack

Diagnostic d'écrans OLED I2C SH1106 128x64 : tableau horloge/statut, mires de test, scanner I2C, benchmark FPS et défilement logiciel (portage de SSD1306 Test de martin bogomolni).

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/gbhobbytech/ssd1306_test)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← Toutes les applications des packs](/fr/apps/pack/)
