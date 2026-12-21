---
title: "SSD1306 Test"
description: "Outil de diagnostic pour écrans OLED I2C SSD1306 (128x64, variantes à bande jaune et monochromes)."
pack: extra
category: "GPIO"
appid: "ssd1306_test"
lastUpdated: false
original: ["https://github.com/martinbogo/ssd1306_test", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test"]
---
# SSD1306 Test

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssd1306_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Displays</span>
</div>

Outil de diagnostic pour écrans OLED I2C SSD1306 (128x64, variantes à bande jaune et monochromes).

![Capture d'écran de SSD1306 Test sur Flipper Zero](/pack/screens/ssd1306_test.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Displays` |
| **Chemin SD** | `/ext/apps/GPIO/Displays/ssd1306_test.fap` |
| **Auteur** | martin bogomolni |
| **Version** | `1.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/ssd1306_test) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/martinbogo/ssd1306_test" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez l'écran OLED SSD1306 : `VCC` → `3.3V` (`pin 9`), `GND` → `pin 18`, `SCL` → `C0` (`pin 16`), `SDA` → `C1` (`pin 15`) (gardez les lignes I2C compatibles 3,3 V).
- Ouvrez `Apps → GPIO → Displays → SSD1306 Test` pour détecter automatiquement l'adresse I2C et lancer les diagnostics ou l'écran en direct Horloge + État.
- Testez pixels et affichage avec des mires (blanc/noir, damier, lignes, bordure, zone couleur, remplissage page, dégradé, formes/texte) et le défilement matériel à 8 vitesses.
- Réglez le contraste (`0`–`255`), les commandes inversion/retournement/alimentation ou le mode mono vs bande jaune ; l'état est enregistré dans `/ext/apps_data/ssd1306_test`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/martinbogo/ssd1306_test)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssd1306_test)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/ssd1306_test)
- [← Toutes les applications des packs](/fr/apps/pack/)
