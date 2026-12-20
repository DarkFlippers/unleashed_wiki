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

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/magspoof.fap` |
| **Auteur** | Zachary Weiss |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/magspoof) |

## Utilisation

- Connectez votre bobine/pilote d'émission MagSpoof (ou lecteur) à des broches GPIO configurables du Flipper et au 5V (broche 1) si nécessaire.
- Placez les fichiers de pistes magnétiques dans `/ext/mag` ou `/ext/magspoof`, puis ouvrez `Apps → GPIO → MagSpoof`.
- Configurez `Input pin`, `Output pin`, `TX via`, `Clock`, `Track`, `Reverse`, `Repeat` et `Interpacket`, puis choisissez `Emulate`.

## Notes du pack

Mode lecture par hummusec - + correctifs GPIO et alimentation.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/zacharyweiss/magspoof_flipper)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/magspoof)
- [← Toutes les applications des packs](/fr/apps/pack/)
