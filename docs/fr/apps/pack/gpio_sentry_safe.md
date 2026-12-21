---
title: "[GPIO] Sentry Safe"
description: "Application exploitant une vulnérabilité permettant d'ouvrir tout coffre-fort électronique Sentry Safe et Master Lock sans code PIN via les broches UART."
pack: base
category: "GPIO"
appid: "gpio_sentry_safe"
lastUpdated: false
original: ["https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe"]
---
# [GPIO] Sentry Safe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_sentry_safe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Application exploitant une vulnérabilité permettant d'ouvrir tout coffre-fort électronique Sentry Safe et Master Lock sans code PIN via les broches UART.

![Capture d'écran de [GPIO] Sentry Safe sur Flipper Zero](/pack/screens/gpio_sentry_safe.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Chemin SD** | `/ext/apps/GPIO/gpio_sentry_safe.fap` |
| **Auteur** | @H4ckd4ddy & @xMasterX (ported to latest firmware) |
| **Version** | `2.0` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/gpio_sentry_safe) |

## Utilisation

- Ouvrez `Apps → GPIO → [GPIO] Sentry Safe` et maintenez `OK` pour afficher le guide de câblage (défilez avec `Up`/`Down`).
- Connectez les lignes UART du coffre-fort aux broches GPIO du Flipper comme indiqué dans le menu d'aide de l'application.
- Choisissez un code à 5 chiffres (ou `00000` pour effacer), sélectionnez `P` (Primary) ou `S` (Secondary), puis appuyez sur `OK` pour envoyer la commande de déverrouillage.

## Guide détaillé

- [Lire le guide complet du wiki pour cette application](/fr/apps/sentry-safe)

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/gpio_sentry_safe)
- [← Toutes les applications des packs](/fr/apps/pack/)
