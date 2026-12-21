---
title: "Longwave Clock"
description: "Décode ou démontre les signaux horaires ondes longues."
pack: extra
category: "GPIO"
appid: "longwave_clock"
lastUpdated: false
original: ["https://github.com/flipper_longwave_clock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_longwave_clock"]
---
# Longwave Clock

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/longwave_clock.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Décode ou démontre les signaux horaires ondes longues.

![Capture d'écran de Longwave Clock sur Flipper Zero](/pack/screens/longwave_clock.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/longwave_clock.fap` |
| **Auteur** | @m7i-org |
| **Version** | `0.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/longwave_clock) |

## Utilisation

- Connectez la sortie d'un récepteur de signal horaire grandes ondes à une broche de données GPIO configurable (`A4`, `A7`, `B2`, `C0` ou `C1`).
- Ouvrez `Apps → GPIO → Longwave Clock` et configurez `Data pin`, `GPIO data` et `Run mode` pour décoder ou simuler des signaux.
- Les configurations DCF77 et MSF sont enregistrées dans `/ext/apps_data/longwave_clock/`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/flipper_longwave_clock)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_longwave_clock)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/longwave_clock)
- [← Toutes les applications des packs](/fr/apps/pack/)
