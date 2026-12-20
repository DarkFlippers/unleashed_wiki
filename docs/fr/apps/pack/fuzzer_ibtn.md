---
title: "iButton Fuzzer"
description: "Fuzzer pour lecteurs iButton."
pack: base
category: "iButton"
appid: "fuzzer_ibtn"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# iButton Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_ibtn.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Fuzzer pour lecteurs iButton.

![Capture d'écran de iButton Fuzzer sur Flipper Zero](/pack/screens/fuzzer_ibtn.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | iButton |
| **Chemin SD** | `/ext/apps/iButton/fuzzer_ibtn.fap` |
| **Auteur** | gid9798 xMasterX |
| **Version** | `1.8` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/fuzzer_ibtn) |

## Utilisation

- Ouvrez `Apps → iButton → iButton Fuzzer` et sélectionnez un protocole (`DS1990` Dallas, `Metakom` ou `Cyfral`) ainsi qu'une liste intégrée ou un dictionnaire `.txt` dans `/ext/ibtnfuzzer`.
- Appliquez les contacts iButton du Flipper sur votre lecteur pour tester des UID par défaut ou fréquents et évaluer sa réponse.

## Notes du pack

original par xMasterX.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/ibutton/fuzzer)

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← Toutes les applications des packs](/fr/apps/pack/)
