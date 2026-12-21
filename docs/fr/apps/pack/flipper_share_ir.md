---
title: "Flipper Share IR"
description: "Transfert direct de fichiers entre Flipper via infrarouge."
pack: base
category: "Infrared"
appid: "flipper_share_ir"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir"]
---
# Flipper Share IR

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_ir.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Infrarouge</span>
</div>

Transfert direct de fichiers entre Flipper via infrarouge.

![Capture d'écran de Flipper Share IR sur Flipper Zero](/pack/screens/flipper_share_ir.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Infrarouge |
| **Chemin SD** | `/ext/apps/Infrared/flipper_share_ir.fap` |
| **Auteur** | @lomalkin |
| **Version** | `1.5` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/flipper_share_ir) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Sur le Flipper récepteur, ouvrez `Apps → Infrared → Flipper Share IR` et choisissez `Receive via IR` ; sur l'émetteur, choisissez `Send via IR`, sélectionnez un fichier et appuyez sur `OK`.
- Maintenez les deux fenêtres IR supérieures face à face ; le transfert semi-duplex atteint ~130 o/s jusqu'à ~30 m en ligne de vue sans interférence IR ambiante.
- Utilise un protocole reprenable aux temporisations choisies pour éviter de déclencher téléviseurs ou climatiseurs ; les fichiers vérifiés par MD5 sont enregistrés dans `/ext/inbox/`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/flipper_share_ir)
- [← Toutes les applications des packs](/fr/apps/pack/)
