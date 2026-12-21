---
title: "DAP Link"
description: "Permet d'utiliser le Flipper comme sonde de débogage pour les appareils ARM, implémentant le protocole CMSIS-DAP."
pack: base
category: "GPIO"
appid: "dap_link"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link"]
---
# DAP Link

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dap_link.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pack Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Permet d'utiliser le Flipper comme sonde de débogage pour les appareils ARM, implémentant le protocole CMSIS-DAP.

| | |
|---|---|
| **Pack** | Pack Base |
| **Catégorie** | GPIO |
| **Sous-dossier** | `Programmers` |
| **Chemin SD** | `/ext/apps/GPIO/Programmers/dap_link.fap` |
| **Version** | `1.4` |
| **Catalogue officiel** | [Officiel (OFW)](https://lab.flipper.net/apps/dap_link) |

## Utilisation

- Ouvrez `Apps → GPIO → Programmers → DAP Link` et consultez `Help and Pinout` pour câbler votre cible ARM en SWD/JTAG avec UART optionnel.
- Configurez `SWC SWD Pins`, `UART Pins` ou `Swap TX RX` selon le câblage de votre carte.
- Branchez le Flipper en USB sur votre ordinateur pour l'utiliser comme sonde de débogage CMSIS-DAP v1/v2 et pont USB-UART.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed **par défaut** et le build <span class="ul-build-tag ul-build-e">e</span>. Pour l'installer séparément, téléchargez le pack Base depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link)
- [Catalogue Flipper Lab](https://lab.flipper.net/apps/dap_link)
- [← Toutes les applications des packs](/fr/apps/pack/)
