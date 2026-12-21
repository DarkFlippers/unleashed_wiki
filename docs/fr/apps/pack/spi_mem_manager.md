---
title: "SPI Mem Manager"
description: "Application pour lire et écrire les puces mémoire SPI de la série 25."
pack: base
category: "GPIO"
appid: "spi_mem_manager"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager"]
---
# SPI Mem Manager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/spi_mem_manager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Application pour lire et écrire les puces mémoire SPI de la série 25.

![Capture d'écran de SPI Mem Manager sur Flipper Zero](/pack/screens/spi_mem_manager.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Programmers` |
| **Chemin SD** | `/ext/apps/GPIO/Programmers/spi_mem_manager.fap` |
| **Version** | `1.5` |
| **Catalogue officiel** | [Officiel (OFW)](https://lab.flipper.net/apps/spi_mem_manager) |

## Utilisation

- Ouvrez `Apps → GPIO → Programmers → SPI Mem Manager` et consultez `Wiring` pour connecter une puce flash série 25 via SPI (`A7`/`A6`/`B3`/`A4`).
- Lancez `Read` pour sauvegarder des dumps `.bin` dans `/ext/spimem`, ou sélectionnez `Erase` pour effacer la puce.
- Ouvrez `Saved` pour `Write`, `Compare`, consulter `Info` ou `Delete` les fichiers `.bin` enregistrés.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/spi_mem_manager)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/spi_mem_manager)
- [← Toutes les applications des packs](/fr/apps/pack/)
