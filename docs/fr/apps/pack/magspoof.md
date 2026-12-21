---
title: "MagSpoof"
description: "Permet la transmission sans fil de données de pistes magnétiques."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Permet la transmission sans fil de données de pistes magnétiques.

![Capture d'écran de MagSpoof sur Flipper Zero](/pack/screens/magspoof.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/magspoof.fap` |
| **Auteur** | Zachary Weiss |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/magspoof) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/zacharyweiss/magspoof_flipper" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez une carte émettrice MagSpoof à pont en H/bobine (ex. Multi Pass, flipspoof, Electronic Cats Magspoof ; émule uniquement, ne lit pas) aux broches GPIO par défaut `A7`, `A6`, `A4` (remappables) et `5V` (broche 1) si nécessaire.
- Le premier lancement crée `/ext/apps_data/magspoof/` avec des modèles `.mag` d'exemple (lit aussi `/ext/mag` ou `/ext/magspoof`) ; ouvrez `Apps → GPIO → MagSpoof`.
- Configurez `Input pin`, `Output pin`, `TX via` (GPIO ou RFID/NFC/RF/Piezo interne expérimental), `Clock`, `Track`, `Reverse`, `Repeat` et `Interpacket`, puis sélectionnez `Emulate`.
- Placez le coin de la bobine directement sur la tête de lecture du lecteur et ajustez légèrement l'angle/la profondeur sur les lecteurs blindés.

## Notes du pack

Mode lecture par hummusec - + correctifs GPIO et alimentation.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/zacharyweiss/magspoof_flipper)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/magspoof)
- [← Toutes les applications des packs](/fr/apps/pack/)
