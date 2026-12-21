---
title: "HTW"
description: "Télécommande infrarouge pour climatiseur HTW."
pack: extra
category: "Infrared"
appid: "htw_ac_remote"
lastUpdated: false
original: ["https://github.com/sokogen/flipperzero-htw-ac-remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/htw_ac_remote"]
---
# HTW

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/htw_ac_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Infrarouge / ACs</span>
</div>

Télécommande infrarouge pour climatiseur HTW.

![Capture d'écran de HTW sur Flipper Zero](/pack/screens/htw_ac_remote.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Sous-dossier** | `ACs` |
| **Chemin SD** | `/ext/apps/Infrared/ACs/htw_ac_remote.fap` |
| **Auteur** | sokogen |
| **Version** | `1.2` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/htw_ac_remote) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/sokogen/flipperzero-htw-ac-remote" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Infrared → ACs → HTW` (affichage vertical) et pointez la LED IR du Flipper vers un climatiseur HTW.
- Naviguez entre les lignes avec `Up`/`Down`, entre les boutons d'une ligne avec `Left`/`Right`, `OK` pour activer/sélectionner et `Back` pour revenir ou quitter.
- Réglez `Mode` (`Off`/`Cool`/`Auto`/`Dry`/`Heat`/`Fan`), `Fan` (`Auto`/`Low`/`Med`/`High`), la température (`17–30°C` via `-`/`+`) et les options (`Swing`, `Turbo`, `Fresh`, `LED`, `Clean`).
- Utilisez `Timer` (`Left`/`Right` de `0.5h` à `24h`, `OK` pour envoyer) pour l'allumage/arrêt automatique, et activez `Save state` dans `Setup` pour enregistrer dans `/ext/apps_data/htw_ac_remote/state.txt`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/sokogen/flipperzero-htw-ac-remote)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/htw_ac_remote)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/htw_ac_remote)
- [← Toutes les applications des packs](/fr/apps/pack/)
