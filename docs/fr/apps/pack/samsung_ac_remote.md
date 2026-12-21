---
title: "Samsung (Full)"
description: "Télécommande infrarouge pour climatiseurs au protocole Samsung."
pack: extra
category: "Infrared"
appid: "samsung_ac_remote"
lastUpdated: false
original: ["https://github.com/dappermint/samsung-ac-remote-flipper-app", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote"]
---
# Samsung (Full)

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/samsung_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Infrarouge / ACs</span>
</div>

Télécommande infrarouge pour climatiseurs au protocole Samsung.

![Capture d'écran de Samsung (Full) sur Flipper Zero](/pack/screens/samsung_ac_remote.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Sous-dossier** | `ACs` |
| **Chemin SD** | `/ext/apps/Infrared/ACs/samsung_ac_remote.fap` |
| **Auteur** | xMasterX |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/samsung_ac_remote) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/dappermint/samsung-ac-remote-flipper-app" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Infrared → ACs → Samsung (Full)` et pointez la LED IR du Flipper vers un climatiseur Samsung.
- Utilisez le D-pad et `OK` pour contrôler `Power` (marche/arrêt), `Mode` (`cool`/`heat`/`dry`/`fan`/`auto`), `Temp +/-` (`16`–`30 °C`, verrouillé en mode ventilateur), `Fan` (`auto`/`low`/`med`/`high`) et `Swing` vertical.
- Chaque appui envoie la trame complète avec état du climatiseur Samsung ; l'état est enregistré automatiquement dans `/ext/apps_data/samsung_ac_remote/state.txt`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/dappermint/samsung-ac-remote-flipper-app)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/samsung_ac_remote)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/samsung_ac_remote)
- [← Toutes les applications des packs](/fr/apps/pack/)
