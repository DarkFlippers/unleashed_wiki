---
title: "LoRA_Terminal"
description: "Envoie et reçoit des messages via un module émetteur-récepteur LoRa UART externe directement depuis le Flipper Zero."
pack: extra
category: "GPIO"
appid: "lora_terminal"
lastUpdated: false
original: ["https://github.com/aafksab/LORA-Term", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term"]
---
# LoRA_Terminal

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/lora_terminal.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UART</span>
</div>

Envoie et reçoit des messages via un module émetteur-récepteur LoRa UART externe directement depuis le Flipper Zero.

![Capture d'écran de LoRA_Terminal sur Flipper Zero](/pack/screens/lora_terminal.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `UART` |
| **Chemin SD** | `/ext/apps/GPIO/UART/lora_terminal.fap` |
| **Auteur** | aafksab |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/aafksab/LORA-Term" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez votre module LoRa UART au GPIO du Flipper : `TX` (broche 13) → `RX` du module, `RX` (broche 14) → `TX` du module et `GND` (broche 8 ou 18) ; évitez d'alimenter depuis `3.3V` (broche 9) qui ne supporte pas le branchement à chaud.
- Ouvrez `Apps → GPIO → UART → LoRA_Terminal` pour régler le débit en bauds, lire les journaux/sorties UART et envoyer des commandes texte ou rapides.
- Utilisez le clavier de console personnalisé pour saisir les commandes ; maintenez les touches pour accéder aux symboles supplémentaires.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/aafksab/LORA-Term)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/LORA_term)
- [← Toutes les applications des packs](/fr/apps/pack/)
