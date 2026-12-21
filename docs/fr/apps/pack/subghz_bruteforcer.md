---
title: "Sub-GHz Bruteforcer"
description: "BruteForcer Sub-GHz issu du firmware Unleashed."
pack: base
category: "Sub-GHz"
appid: "subghz_bruteforcer"
lastUpdated: false
original: ["https://github.com/derskythe/flipperzero-subbrute", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute"]
---
# Sub-GHz Bruteforcer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_bruteforcer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

BruteForcer Sub-GHz issu du firmware Unleashed.

![Capture d'écran de Sub-GHz Bruteforcer sur Flipper Zero](/pack/screens/subghz_bruteforcer.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/subghz_bruteforcer.fap` |
| **Auteur** | @derskythe & xMasterX |
| **Version** | `4.3` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/derskythe/flipperzero-subbrute" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Sub-GHz Bruteforcer`, choisissez un protocole/fréquence avec `Up`/`Down` (CAME 12 bits 433 MHz par défaut) et appuyez sur `OK` pour démarrer.
- Réglez les répétitions d'essai avec `Left`/`Right` (3 par code par défaut ; augmenter aide face aux récepteurs exigeants mais ralentit le balayage).
- Prend en charge CAME, NICE, Ansonic, Holtek HT12X, Chamberlain, Linear et UNILARM (combinaisons DIP), ainsi que `TimeDelay`, `Repeats`, `Te`, `PT2262Code` et `Show Extra`.
- Enregistrez les codes trouvés en fichiers `.sub` dans `/ext/subghz` ; appuyez sur `Back` pour quitter.

## Notes du pack

original par Ganapati et xMasterX.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/subghz/bruteforce)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/derskythe/flipperzero-subbrute)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute)
- [← Toutes les applications des packs](/fr/apps/pack/)
