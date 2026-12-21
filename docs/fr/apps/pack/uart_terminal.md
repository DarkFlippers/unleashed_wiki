---
title: "UART Terminal"
description: "Contrôlez divers appareils via l'interface UART du Flipper Zero."
pack: base
category: "GPIO"
appid: "uart_terminal"
lastUpdated: false
original: ["https://github.com/cool4uma/UART_Terminal/tree/main", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal"]
---
# UART Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uart_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Contrôlez divers appareils via l'interface UART du Flipper Zero.

![Capture d'écran de UART Terminal sur Flipper Zero](/pack/screens/uart_terminal.png)

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `UART` |
| **Chemin SD** | `/ext/apps/GPIO/UART/uart_terminal.fap` |
| **Auteur** | @cool4uma & @rnadyrshin & (some fixes by @xMasterX) |
| **Version** | `1.7` |
| **Catalogue officiel** | [Publié par UFW](https://lab.flipper.net/apps/uart_terminal) |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/cool4uma/UART_Terminal/tree/main" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez l'UART en croisé : Flipper `pin 13` (`TX`) → appareil `RX`, `pin 14` (`RX`) → appareil `TX`, et `pin 8`/`18` (`GND`) → `GND` (évitez le branchement à chaud sur `3V3` `pin 9`).
- Ouvrez `Apps → GPIO → UART → UART Terminal`, configurez le débit en bauds et les broches UART, puis suivez les journaux entrants en mode texte ou hex.
- Envoyez des commandes texte, AT, rapides ou hex brutes à l'aide du clavier de console intégré (maintenez les touches pour saisir des symboles supplémentaires).

## Notes du pack

Nouveau mode et autres améliorations par @rnadyrshin.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/uart_terminal)
- [← Toutes les applications des packs](/fr/apps/pack/)
