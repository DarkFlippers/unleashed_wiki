---
title: "[WS2812B] LED Tester"
description: "Application de test de LED WS2812B conçue pour vérifier le bon fonctionnement des LED WS2812B."
pack: extra
category: "GPIO"
appid: "ws2812b_tester_app"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester"]
---
# [WS2812B] LED Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ws2812b_tester_app.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Application de test de LED WS2812B conçue pour vérifier le bon fonctionnement des LED WS2812B.

![Capture d'écran de [WS2812B] LED Tester sur Flipper Zero](/pack/screens/ws2812b_tester_app.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/ws2812b_tester_app.fap` |
| **Auteur** | jamisonderek |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/ws2812b_tester_app) |

## Utilisation

- Connectez la ligne de données WS2812B à une broche GPIO prise en charge (`A4`, `A6`, `A7`, `B2`, `B3` ou `C3`) ; respectez les limites d'alimentation (3V3 max 1200 mA, 5V broche 1 max 1000 mA).
- Ouvrez `Apps → GPIO → Testers → [WS2812B] LED Tester` et sélectionnez `Test WS2812B`.
- Réglez `LED Pin`, `LED Count`, `LED Pattern`, `LED Brightness`, et n'activez `+5V pin` que si vous alimentez les LED depuis la broche 1.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio/ws2812b_tester)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/ws2812b_tester)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/ws2812b_tester_app)
- [← Toutes les applications des packs](/fr/apps/pack/)
