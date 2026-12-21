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

![Capture d'écran de Scope sur Flipper Zero](/pack/screens/flipperscope.png)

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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/anfractuosity/flipperscope" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez le signal d'entrée (`0V` à `2.5V` max) à la broche 16 (`PC0`) et la masse à la broche 18 (`GND`).
- Ouvrez `Apps → GPIO → Testers → Scope`, configurez `Time period`, `Scale`, `FFT window` et `Measurement` dans `Setup`, puis sélectionnez `Run`.
- Appuyez sur `OK` pour mettre en pause/reprendre la trace en direct ; mesure la fréquence (Hz), les tensions min/max/`Vpp` et effectue une analyse spectrale FFT.
- Les captures `.dat` enregistrées stockent des échantillons ADC bruts 16 bits non signés little-endian (`<H`) convertibles via `(raw / 2500) * 2.5 V`.

## Notes du pack

Corrections furi_bus par @xMasterX.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/anfractuosity/flipperscope)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipperscope)
- [← Toutes les applications des packs](/fr/apps/pack/)
