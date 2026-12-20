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

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/specter.fap` |
| **Auteur** | at0m-b0mb |
| **Version** | `3.1.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/specter) |

## Utilisation

- Ouvrez `Apps → NFC → Specter` et lancez `Sweep - find it` pour détecter passivement les champs 13,56 MHz actifs, ou `Fingerprint - type` pour classifier un lecteur.
- Ajustez `Sensitivity`, `Survey time`, `Meter scale` et les modes d'alerte (`Sound`, `Vibrate`, `LED`, `Stealth`) pour votre balayage.
- Activez `Save findings` pour enregistrer les détections dans `/ext/apps_data/specter/logbook.csv` et `logbook.txt`, ou effacez l'historique via `Clear logbook...`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/specter)
- [← Toutes les applications des packs](/fr/apps/pack/)
