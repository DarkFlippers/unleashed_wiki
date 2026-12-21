---
title: "NFC Comparator"
description: "Outil permettant de vérifier si une carte NFC physique correspond à une copie numérique enregistrée."
pack: extra
category: "NFC"
appid: "nfc_comparator"
lastUpdated: false
original: ["https://github.com/acegoal07/FlipperZero_NFC_Comparator", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator"]
---
# NFC Comparator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nfc_comparator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Outil permettant de vérifier si une carte NFC physique correspond à une copie numérique enregistrée.

![Capture d'écran de NFC Comparator sur Flipper Zero](/pack/screens/nfc_comparator.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | NFC |
| **Chemin SD** | `/ext/apps/NFC/nfc_comparator.fap` |
| **Auteur** | acegoal07 |
| **Version** | `2.3` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/acegoal07/FlipperZero_NFC_Comparator" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → NFC → NFC Comparator` et choisissez `Compare Tools` ou `Finder Tools`.
- Utilisez `Select NFC Card` pour choisir un fichier `.nfc` dans `/ext/nfc`, puis lancez `Start Physical` (vérifie UID, longueur d'UID, protocole) ou `Start Digital` (compare aussi les données NFC).
- Utilisez `Finder Tools` pour retrouver les fichiers `.nfc` enregistrés correspondant à une carte physique scannée ou repérer des doublons numériques (dont les correspondances partielles à UID identique et >80 % de données communes).
- Ouvrez `Settings` pour activer/désactiver `Recursive Search` (activé par défaut) afin de scanner les sous-dossiers de `/ext/nfc`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/acegoal07/FlipperZero_NFC_Comparator)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nfc_comparator)
- [← Toutes les applications des packs](/fr/apps/pack/)
