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

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → iButton → iButton Fuzzer` et choisissez un protocole (`DS1990` Dallas, `Metakom` ou `Cyfral`).
- Sélectionnez un mode d'attaque : `Default Values` (liste intégrée), `Load UIDs from file` (`.txt` personnalisé dans `/ext/ibtnfuzzer`), `Load file` (itération d'octets d'une clé FlipperFormat) ou `BFCustomer ID` (force brute sur 1 octet).
- Réglez le délai (`TD`) et le temps d'émulation (`EmT`) de `0.00` à `8.00s` (appui court `±0.01s`, appui long `±0.10s` ; `0.00` utilise le délai non nul minimal) en plaquant les contacts sur votre lecteur.

## Notes du pack

original par xMasterX.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/ibutton/fuzzer)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← Toutes les applications des packs](/fr/apps/pack/)
