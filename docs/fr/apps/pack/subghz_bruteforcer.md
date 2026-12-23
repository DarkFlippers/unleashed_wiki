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

- Ouvrez `Apps → Sub-GHz → Sub-GHz Bruteforcer`, choisissez un protocole/fréquence avec `Up`/`Down` (`CAME 12bit 433MHz` par défaut, ou `BF existing dump` tout en bas pour faire varier 1–2 octets de votre propre fichier `.sub`), réglez les répétitions par protocole avec `Left`/`Right` et appuyez sur `OK`.
- Sur l'écran d'attaque (en pause) : `OK` démarre/arrête, `Left`/`Right` ajuste de `-1`/`+1` (maintenir pour `-50`/`+50`), `Down` réémet le code courant (`Resend`), un appui court sur `Up` (`Save`) enregistre un fichier `.sub` dans `/ext/subghz`, et **maintenir `Up`** ouvre le menu **Extra Settings**.
- Dans **Extra Settings** (maintenir `Up` en pause), modifiez les valeurs avec `Left`/`Right` et appuyez sur `OK` sur `Show Extra` pour révéler toutes les options par protocole (sauvegardées automatiquement avec `Back` dans `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`) :
- `TimeDelay` (`0`–`255` ms, défaut `6`) : pause entre deux codes émis (plus court est plus rapide, plus long aide les récepteurs lents) ; `Repeats` (`1`–`100`) : émissions par code (synchronisé avec `Left`/`Right` dans la liste principale).
- `Te` (`100`–`600` µs, affiché sur les protocoles avec `TE` comme Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 ou les fichiers `.sub` chargés avec `TE`) : remplace la durée d'impulsion de base en cas de dérive d'oscillateur ; `PT2262Code` (PT2262 uniquement : `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001`) : choisit le code bouton/ouverture ajouté après les 8 interrupteurs DIP.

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
