---
title: "Dallas Tester"
description: "Testeur en lecture seule pour clés et vierges Dallas iButton : mesure le temps bas de détection de présence 1-Wire (tPDL) avec le compteur de cycles DWT, avec plage/gigue, tPDH et code famille. N'écrit jamais sur la clé."
pack: base
category: "iButton"
appid: "dallas_tester"
lastUpdated: false
original: ["https://github.com/DarkFlippers/flipper-dallas-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester"]
---
# Dallas Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dallas_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Testeur en lecture seule pour clés et vierges Dallas iButton : mesure le temps bas de détection de présence 1-Wire (tPDL) avec le compteur de cycles DWT, avec plage/gigue, tPDH et code famille. N'écrit jamais sur la clé.

![Capture d'écran de Dallas Tester sur Flipper Zero](/pack/screens/dallas_tester.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | iButton |
| **Chemin SD** | `/ext/apps/iButton/dallas_tester.fap` |
| **Auteur** | mishamyte |
| **Version** | `0.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/DarkFlippers/flipper-dallas-tester" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → iButton → Dallas Tester`, sélectionnez `Test` (appareil de mesure en lecture seule ; n'écrit jamais) et plaquez une clé ou un vierge DS1990A/RW1990/TM1990 sur les contacts iButton du Flipper.
- Vérifiez `FAM` (`01` pour DS1990), `CRC ok`, la médiane `tPDL` (`~100–160 µs` est sain ; les clones autour de `80–90 µs` échouent sur les interphones stricts comme Vizit), la plage `lo`-`hi` et la gigue `sdN` (`sd0`–`sd2` indique une grande stabilité).
- Indique également le délai médian `tPDH` et `n=N` impulsions valides sur 24 réinitialisations par lot.
- Un clignotement LED vert unique confirme la détection d'une clé ; `Bus low / Check contacts` signale un bus 1-Wire en court-circuit ou bloqué.

## Notes du pack

Banc de mesure en lecture seule tPDL et code famille pour clés et vierges iButton / Dallas (DS1990A, RW1990, TM1990 …).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Toutes les applications des packs](/fr/apps/pack/)
