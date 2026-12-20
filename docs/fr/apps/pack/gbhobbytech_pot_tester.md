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

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Auteur** | Enlighten Tech |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez un potentiomètre passif aux broches `B2` (broche 6, pull-up), `C3` (broche 7, ADC) et GND du Flipper.
- Ouvrez `Apps → GPIO → Testers → Pot Tester` pour afficher la position en direct, lancer une analyse par balayage en 3 passes et identifier résistance et courbe.
- Étalonnez avec une résistance de référence ; les données d'étalonnage sont enregistrées dans `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Notes du pack

Testeur de potentiomètres passifs (pull-up PB2 + ADC PC3) : cadran de position en direct, analyse par balayage en 3 passes, identification de résistance/courbe et étalonnage par résistance de référence.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/gbhobbytech/flipper-pot-tester)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Toutes les applications des packs](/fr/apps/pack/)
