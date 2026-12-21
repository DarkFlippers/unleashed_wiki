---
title: "T5577 MultiWriter"
description: "Écrit jusqu'à trois clés EM4100 sur un seul tag T5577, les relit et verrouille le tag."
pack: extra
category: "RFID"
appid: "t5577_multiwriter"
lastUpdated: false
original: ["https://github.com/Leptopt1los/t5577_multiwriter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter"]
---
# T5577 MultiWriter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_multiwriter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Écrit jusqu'à trois clés EM4100 sur un seul tag T5577, les relit et verrouille le tag.

![Capture d'écran de T5577 MultiWriter sur Flipper Zero](/pack/screens/t5577_multiwriter.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | RFID |
| **Chemin SD** | `/ext/apps/RFID/t5577_multiwriter.fap` |
| **Auteur** | @Leptopt1los & (improved by @mishamyte) |
| **Version** | `0.3` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/t5577_multiwriter) |

## Utilisation

- Ouvrez `Apps → RFID → T5577 MultiWriter` et utilisez `Write first key`, `Write second key` et `Write third key` pour écrire jusqu'à trois clés EM4100 `.rfid` sur un seul T5577.
- Lancez `Check tag` pour vérifier les blocs écrits et `Test tag` pour compter 50 trames et confirmer la diffusion de toutes les clés programmées.
- Gérez la protection par mot de passe avec `Password`, `Lock tag` et `Unlock tag` (remarque : les lecteurs exigeant des trames identiques consécutives rejetteront les badges multi-clés).

## Notes du pack

Écritures vérifiées, contrôle du tag, test lecteur et mot de passe par mishamyte.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Leptopt1los/t5577_multiwriter)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/t5577_multiwriter)
- [← Toutes les applications des packs](/fr/apps/pack/)
