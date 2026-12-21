---
title: "Varta"
description: "Application pour travailler avec les clés et lecteurs Varta-M."
pack: base
category: "RFID"
appid: "varta"
lastUpdated: false
original: ["https://github.com/DarkFlippers/varta", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta"]
---
# Varta

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/varta.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Application pour travailler avec les clés et lecteurs Varta-M.

![Capture d'écran de Varta sur Flipper Zero](/pack/screens/varta.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | RFID |
| **Chemin SD** | `/ext/apps/RFID/varta.fap` |
| **Auteur** | mishamyte |
| **Version** | `1.1` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/DarkFlippers/varta" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → RFID → Varta` et sélectionnez `Read` avec un badge Varta-M (`АКД-2020М`) au dos du Flipper pour vérifier son ID et son marqueur anti-copie caché.
- La lecture indique `Genuine key`, `Unprotected clone` (simple copie EM4100 qui n'ouvrira pas les portes), `Not a Varta key` ou `Not an EM4100`.
- Utilisez `Add Manually` pour reconstruire une clé fonctionnelle complète à partir du seul numéro d'ID imprimé sur un badge.
- Lancez `Emulate` pour ouvrir les interphones compatibles, `Info` pour inspecter les champs ou `Save T5577 Dump` pour écrire un dump `.rfid` dans `/ext/lfrfid`.

## Notes du pack

Lire, identifier et émuler des clés d'interphone Варта-М (Varta-M), reconstruire une clé fonctionnelle à partir du numéro inscrit sur le badge et vérifier ce que demande un lecteur.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/varta)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/varta)
- [← Toutes les applications des packs](/fr/apps/pack/)
