---
title: "Music to Sub-GHz Radio"
description: "Convertit les fichiers musicaux Flipper (.FMF et .TXT) en fichiers Sub-GHz (.SUB)."
pack: extra
category: "Sub-GHz"
appid: "fmf_to_sub"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/fmf_to_sub", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmf_to_sub"]
---
# Music to Sub-GHz Radio

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fmf_to_sub.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Convertit les fichiers musicaux Flipper (.FMF et .TXT) en fichiers Sub-GHz (.SUB).

![Capture d'écran de Music to Sub-GHz Radio sur Flipper Zero](/pack/screens/fmf_to_sub.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/fmf_to_sub.fap` |
| **Auteur** | jamisonderek |
| **Version** | `1.2` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/fmf_to_sub) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/fmf_to_sub" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Music to Sub-GHz Radio`, choisissez `Configure`, définissez `Frequency` et `Modulation` (`AM650` convient bien par défaut), puis appuyez sur `Back`.
- Sélectionnez `Convert`, utilisez `Left`/`Right` pour choisir le numéro de fichier `.sub` de sortie, appuyez sur `OK` et choisissez un morceau `.fmf` ou `.txt` pour exporter `Flip<N>.sub` dans `/ext/subghz/`.
- Pour écouter sur un autre Flipper, ouvrez `Sub-GHz → Read RAW → Configure`, réglez les mêmes `Frequency` et `Modulation`, mettez `Sound` sur `On`, appuyez sur `Back` puis sur `OK` (`Rec`).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/fmf_to_sub)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fmf_to_sub)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/fmf_to_sub)
- [← Toutes les applications des packs](/fr/apps/pack/)
