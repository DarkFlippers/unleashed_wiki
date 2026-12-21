---
title: "ProtoView"
description: "Outil de détection, visualisation, édition et rejeu de signaux numériques."
pack: base
category: "Sub-GHz"
appid: "protoview"
lastUpdated: false
original: ["https://github.com/antirez/protoview", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview"]
---
# ProtoView

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/protoview.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Analyzers</span>
</div>

Outil de détection, visualisation, édition et rejeu de signaux numériques.

![Capture d'écran de ProtoView sur Flipper Zero](/pack/screens/protoview.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Sous-dossier** | `Analyzers` |
| **Chemin SD** | `/ext/apps/Sub-GHz/Analyzers/protoview.fap` |
| **Auteur** | @antirez & (fixes by @xMasterX) |
| **Version** | `1.3` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/protoview) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/antirez/protoview" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → Analyzers → ProtoView` pour capturer et visualiser des trains d'impulsions Sub-GHz bruts.
- Appuyez sur `Left` et `Right` pour alterner entre les vues de forme d'onde, les réglages fréquence/modulation, les décodeurs de protocoles et les écrans d'édition/relecture ; appuyez sur `Back` pour revenir au plus long signal cohérent.
- Les décodeurs intégrés identifient les capteurs TPMS (Renault, Toyota, Schrader, Citroën, Ford), Microchip HCS200/300/301 KeeLoq, thermomètres Oregon v2 et télécommandes PT2262/SC5262.
- Les signaux décodés peuvent être rééchantillonnés en largeurs d'impulsions théoriques propres puis retransmis.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/antirez/protoview)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/protoview)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/protoview)
- [← Toutes les applications des packs](/fr/apps/pack/)
