---
title: "Telecrane Control"
description: "Envoie des trames forgées vers des télécommandes de grue 2FSK de type Telecrane (848,93 / 850,92 MHz)."
pack: extra
category: "Sub-GHz"
appid: "crane_remote"
lastUpdated: false
original: ["https://github.com/nmatt0/telecrane-contol", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote"]
---
# Telecrane Control

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/crane_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Envoie des trames forgées vers des télécommandes de grue 2FSK de type Telecrane (848,93 / 850,92 MHz).

![Capture d'écran de Telecrane Control sur Flipper Zero](/pack/screens/crane_remote.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/crane_remote.fap` |
| **Auteur** | nmatt0 |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/nmatt0/telecrane-contol" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Telecrane Control` et choisissez `Sniff RC` (saute les canaux pour capturer le numéro de série d'une télécommande active), `New RC from Serial` ou `My RCs`.
- Le format série est `C` + quartet hex du canal (`C0`–`CF`) + 6 chiffres décimaux pour 3 octets d'ID (ex. `C8123456` = ch8) ; `ch8` (`848.934 MHz`) et `ch9` (`850.918 MHz`) sont vérifiés en radio (pas de `1.9843 MHz`).
- Dans `My RCs`, maintenez `OK` sur une commande (`start`, `stop`, `up`, `down`, `north`, `south`, `east`, `west`, `aux 1-4`) pour émettre en 2FSK tant que le bouton est tenu ; le relâchement envoie une courte queue d'inactivité (sauf `STOP`).
- Les télécommandes enregistrées sont conservées dans `/ext/apps_data/crane_remote` avec les traces `debug.log` par session ; `5V GPIO` (broche 1) est pris en charge pour les modules RF externes.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/nmatt0/telecrane-contol)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote)
- [← Toutes les applications des packs](/fr/apps/pack/)
