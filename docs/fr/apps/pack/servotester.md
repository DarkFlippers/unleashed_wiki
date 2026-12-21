---
title: "ServoTester"
description: "Utilise la broche A7 pour la sortie PWM de servomoteur. Propose plusieurs modes : Manuel, Centre, Auto."
pack: extra
category: "GPIO"
appid: "servotester"
lastUpdated: false
original: ["https://github.com/spin7ion/flipper-servotester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester"]
---
# ServoTester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Utilise la broche A7 pour la sortie PWM de servomoteur. Propose plusieurs modes : Manuel, Centre, Auto.

![Capture d'écran de ServoTester sur Flipper Zero](/pack/screens/servotester.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/servotester.fap` |
| **Auteur** | Alexander Semion |
| **Version** | `1.2` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/servotester) |

## Utilisation

- Connectez le fil de signal PWM du servo à la broche `A7` du Flipper (ainsi que 5V sur la broche 1 / GND si vous alimentez un petit servo depuis le Flipper).
- Ouvrez `Apps → GPIO → Testers → ServoTester` et alternez entre les modes `Manual`, `Center` et `Auto` pour tester le servo.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/spin7ion/flipper-servotester)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/servotester)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/servotester)
- [← Toutes les applications des packs](/fr/apps/pack/)
