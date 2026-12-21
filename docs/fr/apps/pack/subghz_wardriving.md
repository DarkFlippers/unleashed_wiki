---
title: "Sub-GHz WarDriving"
description: "Collecte et enregistre automatiquement les signaux Sub-GHz avec un module GPS (NMEA-UART), basé sur les fonctionnalités du firmware Momentum (par @WillyJL)."
pack: base
category: "Sub-GHz"
appid: "subghz_wardriving"
lastUpdated: false
original: ["https://github.com/Dmitry422/subghz_wardriving", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving"]
---
# Sub-GHz WarDriving

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_wardriving.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Collecte et enregistre automatiquement les signaux Sub-GHz avec un module GPS (NMEA-UART), basé sur les fonctionnalités du firmware Momentum (par @WillyJL).

![Capture d'écran de Sub-GHz WarDriving sur Flipper Zero](/pack/screens/subghz_wardriving.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/subghz_wardriving.fap` |
| **Auteur** | Dmitry422 |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

- Connectez un module GPS NMEA via UART (`TX 13` / `RX 14` ou LPUART `C0`/`C1`), puis ouvrez `Apps → Sub-GHz → Sub-GHz WarDriving`.
- Configurez `GPS source`, `GPS Baudrate`, `GPS Pins`, `Module`, `Frequency` et `Modulation` (ainsi que `Bin RAW` ou `Remove Duplicates`).
- Lancez le scan pour enregistrer automatiquement les captures Sub-GHz géolocalisées dans `/ext/subghz/wardriving`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Dmitry422/subghz_wardriving)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz_wardriving)
- [← Toutes les applications des packs](/fr/apps/pack/)
