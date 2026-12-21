---
title: "Flame RNG"
description: "Générateur de nombres aléatoires conçu pour exploiter des flammes et autres sources infrarouges."
pack: extra
category: "Infrared"
appid: "flame_rng"
lastUpdated: false
original: ["https://github.com/OrionW06/Flame-RNG", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng"]
---
# Flame RNG

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flame_rng.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Infrarouge</span>
</div>

Générateur de nombres aléatoires conçu pour exploiter des flammes et autres sources infrarouges.

![Capture d'écran de Flame RNG sur Flipper Zero](/pack/screens/flame_rng.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Chemin SD** | `/ext/apps/Infrared/flame_rng.fap` |
| **Auteur** | OrionW06 |
| **Version** | `0.3` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/flame_rng) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/OrionW06/Flame-RNG" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Infrared → Flame RNG` et pointez le récepteur IR du Flipper vers une flamme (comme un briquet) ou une autre source IR variable.
- Échantillonnez les fluctuations IR via les commandes à l'écran pour générer des valeurs aléatoires enregistrées dans `/ext/random_gen`.
- Outil de preuve de concept uniquement : l'entropie IR collectée depuis une flamme est trop limitée pour un usage cryptographique ou critique.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/OrionW06/Flame-RNG)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flame_rng)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flame_rng)
- [← Toutes les applications des packs](/fr/apps/pack/)
