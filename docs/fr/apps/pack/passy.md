---
title: "Passport Reader"
description: "Lit les passeports électroniques et titres de voyage eMRTD en NFC via l'authentification BAC."
pack: extra
category: "NFC"
appid: "passy"
lastUpdated: false
original: ["https://github.com/bettse/passy", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy"]
---
# Passport Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/passy.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Lit les passeports électroniques et titres de voyage eMRTD en NFC via l'authentification BAC.

![Capture d'écran de Passport Reader sur Flipper Zero](/pack/screens/passy.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/passy.fap` |
| **Auteur** | bettse |
| **Version** | `1.6` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/passy) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/bettse/passy" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → Passport Reader` et saisissez les identifiants BAC de la zone MRZ du passeport : numéro de passeport, date de naissance et date d'expiration.
- Maintenez le dos du Flipper Zero à plat sur la puce NFC du passeport électronique (ePassport / eMRTD) pour vous authentifier et lire ses données.
- Activez le mode `Debug` du Flipper pour débloquer le menu caché `Advanced` permettant d'inspecter des groupes de données (DG) supplémentaires.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/bettse/passy)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/passy)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/passy)
- [← Toutes les applications des packs](/fr/apps/pack/)
