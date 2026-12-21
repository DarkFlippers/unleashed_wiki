---
title: "Flipper Share"
description: "Transfert direct de fichiers entre Flipper via Sub-GHz."
pack: base
category: "Sub-GHz"
appid: "flipper_share"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share"]
---
# Flipper Share

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Transfert direct de fichiers entre Flipper via Sub-GHz.

![Capture d'écran de Flipper Share sur Flipper Zero](/pack/screens/flipper_share.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/flipper_share.fap` |
| **Auteur** | @lomalkin |
| **Version** | `1.5` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/flipper_share) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Sur le Flipper récepteur, ouvrez `Apps → Sub-GHz → Flipper Share` et sélectionnez `Receive` ; sur l'émetteur, sélectionnez `Send`, choisissez un fichier et appuyez sur `OK`.
- Transfère tout fichier sans matériel additionnel via le CC1101 interne à ~700 o/s avec protocole reprenable et vérification d'intégrité ; gère la diffusion pour plusieurs récepteurs simultanés.
- Attendez la fin de la vérification MD5 ; les fichiers reçus sont enregistrés dans `/ext/inbox/`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipper_share)
- [← Toutes les applications des packs](/fr/apps/pack/)
