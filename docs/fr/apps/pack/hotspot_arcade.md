---
title: "Hotspot Arcade"
description: "Héberge un point d'accès de jeux multijoueurs hors ligne sur une carte Wi-Fi ESP32 (carte de développement S2 officielle, WROOM ou C5)."
pack: extra
category: "GPIO"
appid: "hotspot_arcade"
lastUpdated: false
original: ["https://github.com/tarikbc/hotspot-arcade", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade"]
---
# Hotspot Arcade

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/hotspot_arcade.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Héberge un point d'accès de jeux multijoueurs hors ligne sur une carte Wi-Fi ESP32 (carte de développement S2 officielle, WROOM ou C5).

![Capture d'écran de Hotspot Arcade sur Flipper Zero](/pack/screens/hotspot_arcade.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/hotspot_arcade.fap` |
| **Auteur** | Tarik Caramanico |
| **Version** | `1.10.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/hotspot_arcade) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/tarikbc/hotspot-arcade" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez une carte ESP32 prise en charge (WiFi Dev Board officielle `ESP32-S2`, `ESP32 WROOM` ou `ESP32-C5`) sur l'UART (`TX` 13 / `RX` 14) et `5V` (broche 1).
- Ouvrez `Apps → GPIO → ESP32 → Hotspot Arcade`, choisissez le modèle de carte et démarrez le point d'accès Wi-Fi ouvert ; les téléphones voisins rejoignent via portail captif dans leur navigateur sans Internet ni installation d'application.
- Le Flipper gère le salon/tableau des scores tandis que l'ESP32 héberge 20 jeux joués sur téléphone (`Trivia` depuis des packs SD, `Would You Rather`, `Word Scramble`, `Spectrum`, `Kiss Marry Kill`, `Secrets`) avec avatars emoji et réactions.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/tarikbc/hotspot-arcade)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/hotspot_arcade)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/hotspot_arcade)
- [← Toutes les applications des packs](/fr/apps/pack/)
