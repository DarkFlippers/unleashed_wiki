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

- Ouvrez `Apps → iButton → Dallas Tester` et choisissez `Test` (appareil de mesure en lecture seule ; n'écrit jamais sur les clés).
- Appliquez une clé ou un badge vierge Dallas iButton (DS1990A, RW1990, TM1990) sur les contacts iButton du Flipper.
- Vérifiez `FAM` (`01` pour DS1990), `CRC ok` et le `tPDL` médian (~100–160 µs indique un badge vierge fiable pour les interphones exigeants).

## Notes du pack

Banc de mesure en lecture seule tPDL et code famille pour clés et vierges iButton / Dallas (DS1990A, RW1990, TM1990 …).

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/flipper-dallas-tester)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper-dallas-tester)
- [← Toutes les applications des packs](/fr/apps/pack/)
