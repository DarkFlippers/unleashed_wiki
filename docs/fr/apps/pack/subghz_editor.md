---
title: "Sub-GHz Editor"
description: "Éditeur Sub-GHz : modifie les préréglages de fréquence, les fréquences personnalisées et les codes de clé dans les fichiers Sub-GHz enregistrés."
pack: extra
category: "Sub-GHz"
appid: "subghz_editor"
lastUpdated: false
original: ["https://github.com/vazgen3201/flipper-subghz-editor", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor"]
---
# Sub-GHz Editor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_editor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Files</span>
</div>

Éditeur Sub-GHz : modifie les préréglages de fréquence, les fréquences personnalisées et les codes de clé dans les fichiers Sub-GHz enregistrés.

![Capture d'écran de Sub-GHz Editor sur Flipper Zero](/pack/screens/subghz_editor.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Sous-dossier** | `Files` |
| **Chemin SD** | `/ext/apps/Sub-GHz/Files/subghz_editor.fap` |
| **Auteur** | Vazgen Grigoryan |
| **Version** | `1.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/subghz_editor) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/vazgen3201/flipper-subghz-editor" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Files → Sub-GHz Editor` et choisissez `Open .sub File` dans `/ext/subghz` (ou ouvrez un `.sub` directement depuis le gestionnaire de fichiers).
- Inspectez `Proto:`, parcourez les préréglages de fréquence standard (`315`–`915 MHz`) ou saisissez une valeur personnalisée en Hz/MHz validée pour les bandes CC1101 (`300–348`, `387–464`, `779–928 MHz`).
- Éditez la charge utile hexadécimale `Key:` sur l'appareil avec validation hex en direct.
- Sélectionnez `Save (Overwrite)` pour modifier le fichier sur place ou `Save As Copy` pour écrire une copie `_edit.sub` séparée.

## Notes du pack

Modifie le préréglage de fréquence, la fréquence personnalisée et le code hexadécimal de clé des fichiers .sub enregistrés, écrase sur place ou enregistre en copie.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/vazgen3201/flipper-subghz-editor)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/subghz_editor)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/subghz_editor)
- [← Toutes les applications des packs](/fr/apps/pack/)
