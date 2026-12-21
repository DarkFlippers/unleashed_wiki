---
title: "SWD Probe"
description: "Sonde ARM SWD (Single Wire Debug)."
pack: base
category: "GPIO"
appid: "swd_probe"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-swd_probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe"]
---
# SWD Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/swd_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Sonde ARM SWD (Single Wire Debug).

![Capture d'écran de SWD Probe sur Flipper Zero](/pack/screens/swd_probe.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Programmers` |
| **Chemin SD** | `/ext/apps/GPIO/Programmers/swd_probe.fap` |
| **Auteur** | @g3gg0 & (fixes by @xMasterX) |
| **Version** | `1.4` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/swd_probe) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/g3gg0/flipper-swd_probe" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Reliez le `GND` du Flipper à la carte cible et branchez deux pointes de touche sur deux broches quelconques du connecteur GPIO du Flipper.
- Ouvrez `Apps → GPIO → Programmers → SWD Probe` et sondez les pastilles de la cible jusqu'à ce que le Flipper émette un bip et affiche le brochage SWD détecté ainsi que le registre d'identifiant de puce.
- Pour l'automatisation, placez des scripts `.swd` dans `/sd/swd/` utilisant des commandes telles que `apscan`, `apselect`, `mem_dump`, `mem_write`, `swd_clock_delay` et `block_size` (`4`–`4096`).

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/g3gg0/flipper-swd_probe)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/swd_probe)
- [← Toutes les applications des packs](/fr/apps/pack/)
