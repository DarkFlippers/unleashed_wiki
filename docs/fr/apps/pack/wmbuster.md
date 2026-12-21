---
title: "wM-Buster"
description: "Écouteur EU wM-Bus : T1/C1/T+C/S1, AES-128 mode 5, OMS DIF/VIF, pilotes fabricants. Réception uniquement (RX-only)."
pack: extra
category: "Sub-GHz"
appid: "wmbuster"
lastUpdated: false
original: ["https://github.com/i12bp8/wmbuster", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster"]
---
# wM-Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wmbuster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Écouteur EU wM-Bus : T1/C1/T+C/S1, AES-128 mode 5, OMS DIF/VIF, pilotes fabricants. Réception uniquement (RX-only).

![Capture d'écran de wM-Buster sur Flipper Zero](/pack/screens/wmbuster.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Sous-dossier** | `Sensors` |
| **Chemin SD** | `/ext/apps/Sub-GHz/Sensors/wmbuster.fap` |
| **Auteur** | wm-buster |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/i12bp8/wmbuster" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Sensors → wM-Buster` pour écouter passivement les compteurs sans fil M-Bus UE en 868 MHz (strictement réception seule ; utilisez uniquement sur vos propres compteurs).
- Configurez `Mode` (`T+C` par défaut décode T1 et C1, ou `T1`/`C1`/`S1`), `Filter`, `Sort by` et `Module` dans `Settings`, puis lancez `Scan`.
- Sélectionnez n'importe quel compteur dans la liste RSSI/paquets pour inspecter les valeurs EN 13757-3 décodées, l'hex brut et les statistiques de trames.
- Ajoutez des clés AES-128 mode 5 dans `Keys` (ou déposez `keys.csv` sur la SD) et activez `Log to SD` pour enregistrer les télégrammes dans `/ext/apps_data/wmbuster/` pour `wmbusmeters`/`rtl_433`.
- Un CC1101 externe optionnel se branche en `SPI` (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) et `5V` (`pin 1`).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/i12bp8/wmbuster)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Toutes les applications des packs](/fr/apps/pack/)
