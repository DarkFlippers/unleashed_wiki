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

- Reliez votre périphérique série à l'UART du Flipper (`TX 13` / `RX 14` ou la paire UART alternative) et à `GND`.
- Ouvrez `Apps → GPIO → UART → UART Terminal`, choisissez le débit en bauds et les broches UART, puis lisez les données en direct en mode texte ou hexadécimal.
- Envoyez des commandes texte, commandes AT, commandes rapides ou paquets binaires hexadécimaux bruts directement depuis le terminal.

## Notes du pack

Nouveau mode et autres améliorations par @rnadyrshin.

## Comment l'obtenir

Préinstallée dans le build Unleashed par défaut et le build e. Pour l'installer séparément, téléchargez le pack Base depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://github.com/cool4uma/UART_Terminal/tree/main)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uart_terminal)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/uart_terminal)
- [← Toutes les applications des packs](/fr/apps/pack/)
