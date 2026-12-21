---
title: "BarCode ScannerE"
description: "Émule un lecteur de codes-barres pour tester des caisses enregistreuses. Pourquoi acheter une douchette quand vous avez un Flipper ?"
pack: extra
category: "USB"
appid: "bc_scanner"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_bc_scanner_emulator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator"]
---
# BarCode ScannerE

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/bc_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">USB</span>
</div>

Émule un lecteur de codes-barres pour tester des caisses enregistreuses. Pourquoi acheter une douchette quand vous avez un Flipper ?

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | USB |
| **Chemin SD** | `/ext/apps/USB/bc_scanner.fap` |
| **Auteur** | Igor Danilov |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/bc_scanner) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/polarikus/flipper-zero_bc_scanner_emulator" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez le Flipper en USB (émule un port COM à `19200` bauds) ou via `UART (TX 13 / RX 14)`, puis ouvrez `Apps → USB → BarCode ScannerE`.
- En mode fichier, enregistrez des codes-barres en texte brut (y compris les caractères de contrôle GS1/GS) avec l'extension `.bc` dans `/ext/bcscanner`.
- Sélectionnez un fichier `.bc` et appuyez sur `Run` pour transmettre jusqu'à ce que l'affichage atteigne `100%` ; rappuyez sur `Run` pour renvoyer ou `Back` pour quitter.
- Prend aussi en charge une application compagnon Android (`flipper-zero_bc_scanner_emulator-Android-app`) qui scanne codes-barres/QR via la caméra du téléphone et les relaie en BLE RPC sans fichiers `.bc`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/polarikus/flipper-zero_bc_scanner_emulator)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/bc_scanner_emulator)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/bc_scanner)
- [← Toutes les applications des packs](/fr/apps/pack/)
