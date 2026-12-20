---
title: "Scope"
description: "Application oscilloscope : appliquez le signal sur la broche 16/PC0 (tension de 0 V à 2,5 V) et la masse sur la broche 18/GND."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Application oscilloscope : appliquez le signal sur la broche 16/PC0 (tension de 0 V à 2,5 V) et la masse sur la broche 18/GND.

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Auteur** | anfractuosity |
| **Version** | `0.4` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/flipperscope) |

## Utilisation

- Appliquez le signal d'entrée (0 V à 2,5 V max) sur la broche 16 (`PC0`) et reliez la masse à la broche 18 (`GND`).
- Ouvrez `Apps → GPIO → Testers → Scope`, réglez `Time period`, `Scale`, `FFT window` et `Measurement` dans `Setup`, puis choisissez `Run`.

## Notes du pack

Corrections furi_bus par @xMasterX.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/anfractuosity/flipperscope)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipperscope)
- [← Toutes les applications des packs](/fr/apps/pack/)
