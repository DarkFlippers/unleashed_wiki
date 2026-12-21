---
title: "[GPIO] Wire Tester"
description: "Émet un bip si un fil présente une continuité."
pack: extra
category: "GPIO"
appid: "wire_tester"
lastUpdated: false
original: ["https://gitlab.com/unixispower/flipper-wire-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/wire_tester"]
---
# [GPIO] Wire Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wire_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Émet un bip si un fil présente une continuité.

![Capture d'écran de [GPIO] Wire Tester sur Flipper Zero](/pack/screens/wire_tester.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Testers` |
| **Chemin SD** | `/ext/apps/GPIO/Testers/wire_tester.fap` |
| **Auteur** | @unixispower |
| **Version** | `1.0` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/ws2812b_tester_app) |

## Utilisation

- Ouvrez `Apps → GPIO → Testers → [GPIO] Wire Tester`.
- Reliez le fil à tester entre les broches GPIO `6` (`B2`) et `8` ; une continuité valide allume la LED en vert et émet un bip.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://gitlab.com/unixispower/flipper-wire-tester)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/wire_tester)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/ws2812b_tester_app)
- [← Toutes les applications des packs](/fr/apps/pack/)
