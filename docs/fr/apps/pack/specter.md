---
title: "Specter"
description: "Balayage de contre-surveillance : détecte passivement les champs actifs de lecteurs/skimmers NFC 13,56 MHz à proximité (skimmers de terminaux de paiement cachés, lecteurs de porte pirates) via la puce NFC intégrée."
pack: extra
category: "NFC"
appid: "specter"
lastUpdated: false
original: ["https://github.com/at0m-b0mb/Specter-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter"]
---
# Specter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/specter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Balayage de contre-surveillance : détecte passivement les champs actifs de lecteurs/skimmers NFC 13,56 MHz à proximité (skimmers de terminaux de paiement cachés, lecteurs de porte pirates) via la puce NFC intégrée.

![Capture d'écran de Specter sur Flipper Zero](/pack/screens/specter.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/specter.fap` |
| **Auteur** | at0m-b0mb |
| **Version** | `3.1.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/specter) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/at0m-b0mb/Specter-FlipperZero" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → Specter` pour détecter passivement les champs NFC 13,56 MHz actifs sans émettre.
- Choisissez `Sweep` pour localiser un lecteur, `Fingerprint` pour classifier son comportement, `Site Survey` pour inspecter une pièce ou `Watch Mode` pour une surveillance autonome.
- Réglez `Sensitivity`, `Survey time`, `Meter scale` et les alertes (`Sound`, `Vibrate`, `LED`, `Stealth`) selon votre environnement.
- Activez `Save findings` pour journaliser les détections dans `/ext/apps_data/specter/logbook.csv` et `logbook.txt`, ou effacez-les via `Clear logbook...`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/specter)
- [← Toutes les applications des packs](/fr/apps/pack/)
