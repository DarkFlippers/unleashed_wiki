---
title: "AC Detector"
description: "Identifie le protocole infrarouge utilisé par une télécommande de climatiseur."
pack: extra
category: "Infrared"
appid: "ac_detector"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper_ac", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector"]
---
# AC Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ac_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Infrarouge / ACs</span>
</div>

Identifie le protocole infrarouge utilisé par une télécommande de climatiseur.

![Capture d'écran de AC Detector sur Flipper Zero](/pack/screens/ac_detector.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Sous-dossier** | `ACs` |
| **Chemin SD** | `/ext/apps/Infrared/ACs/ac_detector.fap` |
| **Auteur** | xMasterX |
| **Version** | `1.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/xMasterX/flipper_ac" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Infrared → ACs → AC Detector` pour identifier quelle application de télécommande correspond à votre climatiseur.
- Dirigez votre télécommande d'origine vers la fenêtre IR du Flipper et appuyez sur `Power` pour capturer et décoder sa trame.
- Le détecteur indique le protocole IR réel, les marques courantes qui l'utilisent et la télécommande correspondante à ouvrir dans `Apps → Infrared → ACs`.
- Faites toujours une détection plutôt que de deviner d'après le logo : les unités OEM partagent souvent des protocoles entre marques (ex. Mitsubishi Electric vs Heavy Industries, ou télécommandes Sharp/Gree utilisant Kelvinator).

## Notes du pack

Identifie le protocole de climatiseur utilisé par une télécommande.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/xMasterX/flipper_ac)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ac_detector)
- [← Toutes les applications des packs](/fr/apps/pack/)
