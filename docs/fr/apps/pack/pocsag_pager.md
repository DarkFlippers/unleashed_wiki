---
title: "POCSAG Pager"
description: "Reçoit et transmet des messages POCSAG 512/1200/2400 sur les fréquences prises en charge par le CC1101."
pack: base
category: "Sub-GHz"
appid: "pocsag_pager"
lastUpdated: false
original: ["https://github.com/xMasterX/flipper-pager", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager"]
---
# POCSAG Pager

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pocsag_pager.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Reçoit et transmet des messages POCSAG 512/1200/2400 sur les fréquences prises en charge par le CC1101.

![Capture d'écran de POCSAG Pager sur Flipper Zero](/pack/screens/pocsag_pager.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | Sub-GHz |
| **Chemin SD** | `/ext/apps/Sub-GHz/pocsag_pager.fap` |
| **Auteur** | @xMasterX & @Shmuma |
| **Version** | `2.0` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/pocsag_pager) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/xMasterX/flipper-pager" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Ouvrez `Apps → Sub-GHz → POCSAG Pager` pour décoder le POCSAG `512`/`1200`/`2400` bauds (2FSK, déviation 9,5 kHz ; DAPNET `439.9875 MHz` par défaut) ou régler `Frequency` et `Hopping` (CC1101 interne ou externe).
- Pour émettre, définissez `Freq (OK:edit)`, `RIC`, `Speed (baud)`, `Type`, `Polarity` et `Text`, puis sélectionnez `>> Send Message <<`.
- Enregistrez ou rappelez des préréglages `.txt` dans `/ext/apps_data/pocsag_pager/presets` via `Presets (SD)` et `[+] Save Current`.
- Ajoutez des fréquences RX personnalisées en créant `/ext/pocsag/settings.txt` avec des lignes décommentées à 9 chiffres comme `Frequency: 433000000` (ajoutées en fin de sélecteur de fréquence).

## Notes du pack

Meilleur décodeur par htotoo.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/xMasterX/flipper-pager)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/pocsag_pager)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/pocsag_pager)
- [← Toutes les applications des packs](/fr/apps/pack/)
