---
title: "Laser Tag"
description: "Jeu de Laser Tag pour Flipper Zero."
pack: extra
category: "Games"
appid: "laser_tag"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game"]
---
# Laser Tag

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/laser_tag.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">Jeux / Arcade</span>
</div>

Jeu de Laser Tag pour Flipper Zero.

![Capture d'écran de Laser Tag sur Flipper Zero](/pack/screens/laser_tag.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | Jeux |
| **Sous-dossier** | `Arcade` |
| **Chemin SD** | `/ext/apps/Games/Arcade/laser_tag.fap` |
| **Auteur** | @RocketGod-git & @jamisonderek |
| **Version** | `2.3` |
| **Catalogue officiel** | [Publié par l'auteur](https://lab.flipper.net/apps/laser_tag) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Games → Arcade → Laser Tag` sur les Flipper participants et appuyez sur `Left`/`Right` pour choisir l'équipe Rouge ou Bleue.
- Visez les adversaires avec l'émetteur-récepteur IR et appuyez sur `OK` pour tirer, `Down` pour recharger à court de munitions et `Back` pour quitter.
- Branchez ou débranchez à chaud un émetteur IR GPIO externe (ex. Rabbit Labs Masta-Blasta sur `5V` broche 1 / `A7` broche 2) en pleine partie pour changer d'arme.
- Scannez des bonus de munitions RFID `T5577`/`EM4100` : `13 37 00 FD 0A` (universel), `13 37 A1 FD 0A` (Rouge) ou `13 37 B2 FD 0A` (Bleu) — modifiez le dernier octet pour ajuster la quantité rechargée.

## Notes du pack

Fonctionne par infrarouge.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/laser_tag)
- [← Toutes les applications des packs](/fr/apps/pack/)
