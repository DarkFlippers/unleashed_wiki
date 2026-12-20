---
title: "Logic Analyzer"
description: "Utilise le Flipper comme analyseur logique Openbench Logic Sniffer (OLS) dans PulseView."
pack: extra
category: "GPIO"
appid: "logic_analyzer"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-logic_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer"]
---
# Logic Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/logic_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Utilise le Flipper comme analyseur logique Openbench Logic Sniffer (OLS) dans PulseView.

![Capture d'écran de Logic Analyzer sur Flipper Zero](/pack/screens/logic_analyzer.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/logic_analyzer.fap` |
| **Auteur** | @g3gg0 |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/logic_analyzer) |

## Utilisation

- Câblez jusqu'à 8 canaux numériques (`C0` en canal 0, `C1` en canal 1, jusqu'à `A7` en canal 7) et connectez le Flipper à votre ordinateur en USB.
- Ouvrez `Apps → GPIO → Testers → Logic Analyzer`, puis ajoutez un périphérique `Openbench Logic Sniffer (ols)` dans PulseView sur le second port série du Flipper.
- Armez une capture unique (jusqu'à 16 384 échantillons) dans PulseView ; rouvrez la fenêtre de capture entre deux essais si besoin.

## Notes du pack

Mode d'emploi.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/g3gg0/flipper-logic_analyzer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/logic_analyzer)
- [← Toutes les applications des packs](/fr/apps/pack/)
