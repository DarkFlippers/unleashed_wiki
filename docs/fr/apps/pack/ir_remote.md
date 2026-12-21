---
title: "IR Remote"
description: "Associe n'importe quel bouton de télécommande infrarouge à chaque bouton du D-pad du Flipper, offrant une autre manière d'utiliser le Flipper comme télécommande IR."
pack: extra
category: "Infrared"
appid: "ir_remote"
lastUpdated: false
original: ["https://github.com/Hong5489/ir_remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote"]
---
# IR Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Infrarouge</span>
</div>

Associe n'importe quel bouton de télécommande infrarouge à chaque bouton du D-pad du Flipper, offrant une autre manière d'utiliser le Flipper comme télécommande IR.

![Capture d'écran de IR Remote sur Flipper Zero](/pack/screens/ir_remote.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Infrarouge |
| **Chemin SD** | `/ext/apps/Infrared/ir_remote.fap` |
| **Auteur** | @Hong5489 & @friebel & @d4ve10 |
| **Version** | `1.0` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Hong5489/ir_remote" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Placez vos fichiers de correspondance `.txt` dans `/ext/infrared/remote` (ou `/ext/ir_remote`) : `REMOTE: /ext/infrared/<file>.ir` avec noms de signaux courts (`UP`/`DOWN`/`LEFT`/`RIGHT`/`OK`/`BACK`) et longs (`UPHOLD`..`OKHOLD`).
- Ajoutez `REPEATSIGNAL: false` pour désactiver la répétition au maintien, séparez jusqu'à 11 télécommandes dans un fichier par des lignes vides et choisissez en option IR interne ou externe (`5V` broche 1 pris en charge).
- Ouvrez `Apps → Infrared → IR Remote`, choisissez une configuration `.txt`, appuyez/maintenez les boutons pour émettre et maintenez `Back` pour quitter.

## Notes du pack

améliorations par friebel : option maintien et prise en charge RAW par d4ve10.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Hong5489/ir_remote)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote)
- [← Toutes les applications des packs](/fr/apps/pack/)
