---
title: "FlipIRFreq"
description: "Émet en infrarouge en mode porteuse ou impulsions basse fréquence, en salve ou en continu."
pack: extra
category: "Infrared"
appid: "flipirfreq"
lastUpdated: false
original: ["https://github.com/jsammarco/FlipIRFreq", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq"]
---
# FlipIRFreq

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipirfreq.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Infrarouge</span>
</div>

Émet en infrarouge en mode porteuse ou impulsions basse fréquence, en salve ou en continu.

![Capture d'écran de FlipIRFreq sur Flipper Zero](/pack/screens/flipirfreq.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Chemin SD** | `/ext/apps/Infrared/flipirfreq.fap` |
| **Auteur** | jsammarco |
| **Version** | `0.2` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/jsammarco/FlipIRFreq" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Infrared → FlipIRFreq` et réglez `Signal Type` sur `CARR` (`10 kHz`–`1 MHz`) ou `PULSE` (`10.0 Hz`–`500.0 Hz`).
- Réglez `Frequency` avec `Left`/`Right` (`CARR` : appui ±`100 Hz`, maintien ±`1 kHz` ; `PULSE` : appui ±`0.1 Hz`, maintien ±`1.0 Hz`), `Duty Cycle` (`1%`–`99%`) et `Burst Time` (`1 ms`–`5000 ms` en `BURST` vs `CONT`).
- Sélectionnez `IR Output` (`AUTO`, `INT` ou `EXT` sur GPIO `PA7` broche 2) et activez `Transmit` (passe à `STOP` pendant l'émission).
- Les réglages sont conservés entre les lancements dans `/ext/apps_data/flipirfreq/flipirfreq.settings`.

## Notes du pack

Émet en infrarouge en mode porteuse ou impulsions basse fréquence avec fréquence, rapport cyclique et sortie réglables.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/jsammarco/FlipIRFreq)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipIRFreq)
- [← Toutes les applications des packs](/fr/apps/pack/)
