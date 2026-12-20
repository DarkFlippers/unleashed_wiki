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

- Reliez le `GND` du Flipper à la carte cible et connectez deux pointes de touche à deux broches quelconques du connecteur GPIO du Flipper.
- Ouvrez `Apps → GPIO → Programmers → SWD Probe` et touchez les pastilles de test de la cible jusqu'à ce que le Flipper émette un bip sur une réponse SWD valide.
- Lisez le brochage SWD détecté et le registre d'identifiant de puce directement à l'écran.

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/g3gg0/flipper-swd_probe)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/swd_probe)
- [← Toutes les applications des packs](/fr/apps/pack/)
