---
title: "Wiegand Reader"
description: "Permet de tester des lecteurs et claviers Wiegand."
pack: extra
category: "GPIO"
appid: "wiegand_reader"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wiegand"]
---
# Wiegand Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wiegand_reader.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Permet de tester des lecteurs et claviers Wiegand.

![Capture d'écran de Wiegand Reader sur Flipper Zero](/pack/screens/wiegand_reader.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/wiegand_reader.fap` |
| **Auteur** | @jamisonderek |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/wiegand_reader) |

## Utilisation

- Ouvrez `Apps → GPIO → Wiegand Reader` et lisez `Instructions` avant de câbler un lecteur/clavier Wiegand sur le GPIO (`A4`, `A6`, `A7`, `B3`) et le 5V (broche 1).
- Sélectionnez `Read` ou `Scan w/AutoSave` pour capturer les signaux, et `Load` pour consulter les captures enregistrées dans `/ext/apps_data` (à utiliser uniquement sur vos propres appareils).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/gpio)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wiegand)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/wiegand_reader)
- [← Toutes les applications des packs](/fr/apps/pack/)
