---
title: "VK Thermo"
description: "Lit la température de votre implant VivoKey Thermo ou Temptress en NFC. Compatible avec les capteurs TMP112/117/119. Suivi multi-appareils, historique et graphiques."
pack: extra
category: "NFC"
appid: "vk_thermo"
lastUpdated: false
original: ["https://github.com/VivoKey/vkthermo-flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo"]
---
# VK Thermo

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vk_thermo.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Lit la température de votre implant VivoKey Thermo ou Temptress en NFC. Compatible avec les capteurs TMP112/117/119. Suivi multi-appareils, historique et graphiques.

![Capture d'écran de VK Thermo sur Flipper Zero](/pack/screens/vk_thermo.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/vk_thermo.fap` |
| **Auteur** | VivoKey Technologies |
| **Version** | `1.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/VivoKey/vkthermo-flipper" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → VK Thermo` (le scan continu démarre automatiquement) et maintenez l'antenne NFC au-dessus d'un implant ISO15693 VivoKey Thermo ou Temptress.
- Sur l'écran Scan : `Left` ouvre le graphe, `OK` ouvre le journal, `Right` ouvre les réglages (`Temp Unit:`, `EH Timeout:`, `Vibro/Haptic:`, `Sound:`, `LED FX:`), `Back` quitte.
- Dans Journal/Graphe : `Left`/`Right` parcourent les UID suivis ; maintenez `OK` dans le journal pour effacer l'historique ou appuyez sur `OK` dans le graphe pour basculer le mode comparaison.
- Les relevés sont exportés automatiquement par UID dans `/ext/apps_data/vk_thermo/<UID>.csv` (`timestamp,device_type,celsius,fahrenheit,celsius2,fahrenheit2`).

## Notes du pack

Lit la température des implants VivoKey Thermo en NFC ISO 15693.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/VivoKey/vkthermo-flipper)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo)
- [← Toutes les applications des packs](/fr/apps/pack/)
