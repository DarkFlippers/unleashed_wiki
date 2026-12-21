---
title: "Servo Tester 2"
description: "Utilise la broche A7 pour la sortie PWM de servomoteur."
pack: extra
category: "GPIO"
appid: "servotester2"
lastUpdated: false
original: ["https://github.com/mhasbini/ServoTesterApp/tree/master", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp"]
---
# Servo Tester 2

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/servotester2.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Utilise la broche A7 pour la sortie PWM de servomoteur.

![Capture d'écran de Servo Tester 2 sur Flipper Zero](/pack/screens/servotester2.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/servotester2.fap` |
| **Auteur** | @mhasbini |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/mhasbini/ServoTesterApp/tree/master" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez la broche signal PWM du servomoteur sur `A7` du Flipper et reliez l'alimentation du servo avec un `GND` commun au Flipper.
- Ouvrez `Apps → GPIO → Testers → Servo Tester 2` et appuyez sur `Up`/`Down` pour basculer entre les modes `Manual`, `Center` et `Sweep`.
- En mode `Manual` (0°–180°), appuyez sur `Left` pour augmenter l'angle de 10° et sur `Right` pour le réduire de 10°.
- `Center` place le servomoteur à 90° ; `Sweep` alterne entre 0° et 180° toutes les secondes.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/mhasbini/ServoTesterApp/tree/master)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ServoTesterApp)
- [← Toutes les applications des packs](/fr/apps/pack/)
