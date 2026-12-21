---
title: "FlipCrypt"
description: "Chiffre, déchiffre et hache du texte avec un large éventail d'outils cryptographiques classiques et modernes."
pack: extra
category: "Tools"
appid: "flip_crypt"
lastUpdated: false
original: ["https://github.com/Tyl3rA/FlipCrypt", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt"]
---
# FlipCrypt

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flip_crypt.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Outils / Crypto</span>
</div>

Chiffre, déchiffre et hache du texte avec un large éventail d'outils cryptographiques classiques et modernes.

![Capture d'écran de FlipCrypt sur Flipper Zero](/pack/screens/flip_crypt.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Outils |
| **Sous-dossier** | `Crypto` |
| **Chemin SD** | `/ext/apps/Tools/Crypto/flip_crypt.fap` |
| **Auteur** | @Tyl3rA |
| **Version** | `0.7` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/Tyl3rA/FlipCrypt" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Tools → Crypto → FlipCrypt` et choisissez `Ciphers`, `Hashes`, `Other`, `Decode Text` ou `Learn`.
- Inclut 20 chiffrements (AES-128, 3DES, Blowfish, Vigenère, César, ROT-13, etc.), 10 hachages (SHA-1/224/256/384/512, BLAKE-2s, MurmurHash3) et les encodages Base16/32/58/64.
- Sur l'écran de sortie, enregistrez les résultats `.txt` dans `/ext/apps_data/flip_crypt/saved/`, émulez via NFC (`NTAG215`) ou affichez un code QR (options selon la longueur de sortie et la RAM libre).
- Déconnectez `qFlipper` avant de générer des codes QR pour éviter les plantages par manque de mémoire, et ne vous fiez pas aux résultats pour un chiffrement critique.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Tyl3rA/FlipCrypt)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipcrypt)
- [← Toutes les applications des packs](/fr/apps/pack/)
