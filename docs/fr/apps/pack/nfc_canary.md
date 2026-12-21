---
title: "NFC Canary"
description: "Détecteur passif de lecture NFC illicite : déclenche une alarme lorsqu'un lecteur interroge l'appareil."
pack: extra
category: "NFC"
appid: "nfc_canary"
lastUpdated: false
original: ["https://github.com/antitree/nfc_canary", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary"]
---
# NFC Canary

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_canary.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Détecteur passif de lecture NFC illicite : déclenche une alarme lorsqu'un lecteur interroge l'appareil.

![Capture d'écran de NFC Canary sur Flipper Zero](/pack/screens/nfc_canary.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/nfc_canary.fap` |
| **Auteur** | antitree |
| **Version** | `0.2` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/antitree/nfc_canary" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → NFC Canary` pour détecter passivement les lecteurs NFC 13,56 MHz actifs (n'émet jamais ; les cartes/tags passifs ne le déclenchent pas).
- Au lancement, appuyez sur `OK` → `OK` pour tester l'alerte, puis sur `Back` pour armer et garder le Flipper en poche ou dans un sac.
- Testez la détection en plaquant un téléphone NFC déverrouillé contre le dos du Flipper.
- Les événements de lecteurs détectés sont journalisés automatiquement dans `/ext/apps_data/nfc_canary/events.csv`.

## Notes du pack

Détecteur passif de skimming NFC : déclenche une alarme lorsqu'un lecteur interroge l'appareil.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/antitree/nfc_canary)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_canary)
- [← Toutes les applications des packs](/fr/apps/pack/)
