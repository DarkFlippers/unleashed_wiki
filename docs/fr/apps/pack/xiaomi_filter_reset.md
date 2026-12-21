---
title: "Xiaomi Filter Reset"
description: "Réinitialise ou consulte le compteur de durée de vie des filtres NFC de purificateurs d'air Xiaomi."
pack: extra
category: "NFC"
appid: "xiaomi_filter_reset"
lastUpdated: false
original: ["https://github.com/khmm12/flipper-xiaomi-filter-reset", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/xiaomi_filter_reset"]
---
# Xiaomi Filter Reset

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/xiaomi_filter_reset.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Réinitialise ou consulte le compteur de durée de vie des filtres NFC de purificateurs d'air Xiaomi.

![Capture d'écran de Xiaomi Filter Reset sur Flipper Zero](/pack/screens/xiaomi_filter_reset.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/xiaomi_filter_reset.fap` |
| **Auteur** | khmm12 |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/xiaomi_filter_reset) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/khmm12/flipper-xiaomi-filter-reset" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → Xiaomi Filter Reset` et choisissez `Check filter life` ou `Reset filter life`.
- Maintenez l'étiquette/disque NTAG213 du filtre (généralement sur le rebord cartonné) à plat contre le dos du Flipper jusqu'à l'affichage de `Done! Filter life restored to 100%`.
- L'application dérive automatiquement le mot de passe depuis l'UID du tag et réinitialise uniquement le compteur d'usure — nettoyez ou remplacez le média filtrant physique si nécessaire.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/khmm12/flipper-xiaomi-filter-reset)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/xiaomi_filter_reset)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/xiaomi_filter_reset)
- [← Toutes les applications des packs](/fr/apps/pack/)
