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

- Branchez les lignes SWS Telink TLSR aux broches GPIO `C0` (broche 16), `C1` (broche 15) et `C3` (broche 7) du Flipper, ainsi qu'à GND.
- Ouvrez `Apps → GPIO → Programmers → Telink SWS` et utilisez la commande CLI `sws` pour sonder les puces, lire la RAM/les registres et dumper la flash SPI.

## Notes du pack

Maître SWire (SWS) pour puces Telink TLSR : sondage, lecture RAM/registres et dump de la flash SPI par bitbang, piloté via la commande CLI `sws`.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/ngxson/flipper-telink)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/telink_sws)
- [← Toutes les applications des packs](/fr/apps/pack/)
