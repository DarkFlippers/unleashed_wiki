---
title: "Telink SWS"
description: "Maître Telink SWire (SWS) : sonde, lit la RAM/les registres et extrait la mémoire flash SPI."
pack: extra
category: "GPIO"
appid: "telink_sws"
lastUpdated: false
original: ["https://github.com/ngxson/flipper-telink", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws"]
---
# Telink SWS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/telink_sws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Maître Telink SWire (SWS) : sonde, lit la RAM/les registres et extrait la mémoire flash SPI.

![Capture d'écran de Telink SWS sur Flipper Zero](/pack/screens/telink_sws.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Programmers` |
| **Chemin SD** | `/ext/apps/GPIO/Programmers/telink_sws.fap` |
| **Auteur** | ngxson |
| **Version** | `0.1` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/telink_sws) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/ngxson/flipper-telink" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez le signal `SWS` de la cible sur `C0` (`pin 16`), `C1` (`pin 15`) ou `C3` (`pin 7`) du Flipper, `VCC` de la cible sur `3V3` (`pin 9`) et `GND` sur `GND`.
- Ouvrez `Apps → GPIO → Programmers → Telink SWS` et exécutez `sws help` dans la CLI du Flipper pour afficher les commandes ainsi que l'état des broches et temporisations.
- Initialisez une puce TLSR avec `sws power on`, `sws pin c0` et `sws act`, puis identifiez-la via `sws id` et `sws jedec`.
- Extrayez la mémoire flash SPI vérifiée sur la carte SD avec des commandes telles que `sws dump 0 0x80000 /ext/fw.bin`.

## Notes du pack

Maître SWire (SWS) pour puces Telink TLSR : sondage, lecture RAM/registres et dump de la flash SPI par bitbang, piloté via la commande CLI `sws`.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/ngxson/flipper-telink)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/telink_sws)
- [← Toutes les applications des packs](/fr/apps/pack/)
