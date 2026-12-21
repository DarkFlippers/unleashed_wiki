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

![Capture d'écran de SH1106 Test sur Flipper Zero](/pack/screens/gbhobbytech_sh1106_test.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/gbhobbytech/ssd1306_test" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un écran OLED I2C SH1106 128×64 sur `GND` (broche 18), `3.3V` (broche 9), `SCL` `C0` (broche 16) et `SDA` `C1` (broche 15) ; gardez les lignes de données I2C en logique `3.3V` (évitez `5V` sauf si requis pour VCC uniquement).
- Ouvrez `Apps → GPIO → Displays → SH1106 Test` pour lancer le scanner/détecteur I2C, le benchmark FPS, l'écran Horloge + État (batterie/date/nom, compatible bande jaune) et les mires pixels morts/grille/zones couleur.
- Ajustez contraste (`0`–`255`), inversion, retournement H/V, allumage forcé, alimentation, mode mono/bande jaune ou défilement matériel horizontal/diagonal à 8 vitesses ; enregistré dans `/ext/apps_data/gbhobbytech_sh1106_test`.

## Notes du pack

Diagnostic d'écrans OLED I2C SH1106 128x64 : tableau horloge/statut, mires de test, scanner I2C, benchmark FPS et défilement logiciel (portage de SSD1306 Test de martin bogomolni).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/gbhobbytech/ssd1306_test)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_sh1106_test)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/gbhobbytech_sh1106_test)
- [← Toutes les applications des packs](/fr/apps/pack/)
