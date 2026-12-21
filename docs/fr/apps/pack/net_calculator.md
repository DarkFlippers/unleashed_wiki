---
title: "Net Calculator"
description: "Calculatrice de sous-réseaux IPv4 VLSM hors ligne."
pack: extra
category: "Tools"
appid: "net_calculator"
lastUpdated: false
original: ["https://www.wolfror.com/products/netcalculator-for-flipper-zero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator"]
---
# Net Calculator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/net_calculator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Outils</span>
</div>

Calculatrice de sous-réseaux IPv4 VLSM hors ligne.

![Capture d'écran de Net Calculator sur Flipper Zero](/pack/screens/net_calculator.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Outils |
| **Chemin SD** | `/ext/apps/Tools/net_calculator.fap` |
| **Auteur** | WolfRor |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/net_calculator) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/WolfRorDev/Net-Calculator-for-Flipper-Zero" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → Net Calculator`, définissez le réseau parent `IP` (4 octets décimaux, normalisé automatiquement en adresse réseau) et `Prefix` (`/8` à `/30`).
- Sélectionnez `Add host request` pour ajouter jusqu'à 16 besoins en hôtes par sous-réseau (triés automatiquement du plus grand au plus petit avec détection de dépassement).
- Ouvrez `Requests` (`Up`/`Down` sélectionnent, `OK` supprime) pour modifier la liste, ou choisissez `Reset` pour tout effacer.
- Sélectionnez `Calculate` pour calculer hors ligne les adresses IPv4 VLSM de réseau, premier/dernier hôte utilisable et diffusion.

## Notes du pack

Calculatrice réseau et sous-réseaux IP.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://www.wolfror.com/products/netcalculator-for-flipper-zero)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/net_calculator)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/net_calculator)
- [← Toutes les applications des packs](/fr/apps/pack/)
