---
title: "Subghz Rolling Flaws"
description: "Récepteur de codes tournants (version 1.5), conçu pour étudier les failles des codes tournants."
pack: base
category: "Sub-GHz"
appid: "rolling_flaws"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws"]
---
# Subghz Rolling Flaws

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rolling_flaws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Récepteur de codes tournants (version 1.5), conçu pour étudier les failles des codes tournants.

![Capture d'écran de Subghz Rolling Flaws sur Flipper Zero](/pack/screens/rolling_flaws.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/rolling_flaws.fap` |
| **Auteur** | CodeAllNight & jamisonderek |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Subghz Rolling Flaws` (simulateur pédagogique de codes tournants) et allez dans `Config` pour régler `Frequency`, `Protocol`, `Replay attack`, `Window [next]` et `Window [future]`.
- Sélectionnez `Sync Remote` pour appairer une télécommande de test, puis utilisez `Receive Signals` pour expérimenter les failles Replay, Clonage, Window-Next, Future (2 codes adjacents), Rollback, KGB et ENC00 KeeLoq.
- Utilisez `Transmit Signal` ou `Reset count to 0` entre deux scénarios pédagogiques.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws)
- [← Toutes les applications des packs](/fr/apps/pack/)
