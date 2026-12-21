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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/g3gg0/flipper-logic_analyzer" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez jusqu'à 8 canaux numériques (`C0` ch0, `C1` ch1, `C3` ch2, `B2` ch3, `B3` ch4, `A4` ch5, `A6` ch6, `A7` ch7) et connectez le Flipper à votre PC en USB.
- Ouvrez `Apps → GPIO → Testers → Logic Analyzer`, puis ajoutez un périphérique `Openbench Logic Sniffer (ols)` dans PulseView sur le second port série du Flipper (ou lancez `pulseview -d ols:conn=/dev/ttyACM1`).
- Armez une capture unique (jusqu'à `16,384` échantillons, ~100 kHz ; tout déclencheur défini s'active sur changement de signal) et fermez/rouvrez la fenêtre de capture PulseView entre deux essais.

## Notes du pack

Mode d'emploi.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/g3gg0/flipper-logic_analyzer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/logic_analyzer)
- [← Toutes les applications des packs](/fr/apps/pack/)
