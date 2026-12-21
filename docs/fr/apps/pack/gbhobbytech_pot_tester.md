---
title: "Pot Tester"
description: "Teste les potentiomètres passifs et analyse leur réponse électrique."
pack: extra
category: "GPIO"
appid: "gbhobbytech_pot_tester"
lastUpdated: false
original: ["https://github.com/gbhobbytech/flipper-pot-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester"]
---
# Pot Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_pot_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Teste les potentiomètres passifs et analyse leur réponse électrique.

![Capture d'écran de Pot Tester sur Flipper Zero](/pack/screens/gbhobbytech_pot_tester.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Auteur** | Enlighten Tech |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/gbhobbytech/flipper-pot-tester" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez un potentiomètre isolé et hors tension aux broches `6` (`PB2`, extrémité/VCC), `7` (`PC3`, curseur) et `8` (`GND`, extrémité/GND) — n'appliquez jamais de tension externe et ne branchez aucun module alimenté ou numérique.
- Ouvrez `Apps → GPIO → Testers → Pot Tester` et appuyez deux fois sur `OK` dans le menu principal pour le guide de câblage (`Left`/`Right` naviguent dans l'aide).
- Choisissez `Live Test` (capture des butées, position/ADC en direct ; maintenir `OK` pour recalibrer), `Sweep Analysis` (3 balayages réguliers de 3–5 s pour repérer les zones suspectes) ou `Identify Pot` (butées + point milieu pour résistance/courbe).
- Pour `Calibration`, retirez le potentiomètre, reliez une résistance de `4.7`, `10`, `22` ou `47 kΩ` entre les broches `6`+`7` (reliées) et la broche `8`, puis capturez ; enregistré dans `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Notes du pack

Testeur de potentiomètres passifs (pull-up PB2 + ADC PC3) : cadran de position en direct, analyse par balayage en 3 passes, identification de résistance/courbe et étalonnage par résistance de référence.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/gbhobbytech/flipper-pot-tester)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Toutes les applications des packs](/fr/apps/pack/)
