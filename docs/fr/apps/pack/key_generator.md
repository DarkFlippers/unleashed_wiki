---
title: "EM4100 Key generator"
description: "Génère des listes de clés EM4100 à partir d'un fichier de clés RFID sélectionné pour le fuzzer RFID."
pack: extra
category: "RFID"
appid: "key_generator"
lastUpdated: false
original: ["https://github.com/Milk-Cool/fz-em4100-generator", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator"]
---
# EM4100 Key generator

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/key_generator.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Génère des listes de clés EM4100 à partir d'un fichier de clés RFID sélectionné pour le fuzzer RFID.

![Capture d'écran de EM4100 Key generator sur Flipper Zero](/pack/screens/key_generator.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | RFID |
| **Chemin SD** | `/ext/apps/RFID/key_generator.fap` |
| **Auteur** | @Milk-Cool |
| **Version** | `1.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/key_generator) |

## Utilisation

- Ouvrez `Apps → RFID → EM4100 Key generator` et sélectionnez un fichier de clé EM4100 `.rfid` existant dans `/ext/lfrfid`.
- Générez la liste de clés dérivées, enregistrée dans `/ext/rfidfuzzer/generated.txt` pour être utilisée avec l'application RFID Fuzzer.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/Milk-Cool/fz-em4100-generator)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/fz-em4100-generator)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/key_generator)
- [← Toutes les applications des packs](/fr/apps/pack/)
