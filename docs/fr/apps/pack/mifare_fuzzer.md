---
title: "Mifare Fuzzer"
description: "Émule des cartes MIFARE Classic avec différents UID pour observer la réaction d'un lecteur."
pack: extra
category: "NFC"
appid: "mifare_fuzzer"
lastUpdated: false
original: ["https://github.com/spheeere98/mifare_fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer"]
---
# Mifare Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/mifare_fuzzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC / MIFARE</span>
</div>

Émule des cartes MIFARE Classic avec différents UID pour observer la réaction d'un lecteur.

![Capture d'écran de Mifare Fuzzer sur Flipper Zero](/pack/screens/mifare_fuzzer.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Sous-dossier** | `MIFARE` |
| **Chemin SD** | `/ext/apps/NFC/MIFARE/mifare_fuzzer.fap` |
| **Auteur** | @spheeere98 @Sil333033 |
| **Version** | `1.5` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/mifare_fuzzer) |

## Utilisation

- Ouvrez `Apps → NFC → MIFARE → Mifare Fuzzer` et choisissez `Classic 1k`, `Classic 4k`, `Ultralight` ou `From file` (`.nfc` dans `/ext/nfc`).
- Sélectionnez `Test Values`, `Random Values` ou `Load UIDs from file` (listes `.txt` dans `/ext/mifare_fuzzer`).
- Approchez le Flipper d'un lecteur pour faire défiler les UID émulés et observer la réaction du lecteur.

## Notes du pack

Correction du plantage à la sortie. / Mise à jour : porté vers la nouvelle API NFC par @Sil333033.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/spheeere98/mifare_fuzzer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/mifare_fuzzer)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/mifare_fuzzer)
- [← Toutes les applications des packs](/fr/apps/pack/)
