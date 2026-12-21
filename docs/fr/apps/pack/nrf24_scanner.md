---
title: "NRF24 Scanner"
description: "Balaye les canaux nRF24L01+ à 2,4 GHz pour découvrir les appareils sans fil actifs et consigner leurs adresses."
pack: extra
category: "GPIO"
appid: "nrf24_scanner"
lastUpdated: false
original: ["https://github.com/vad7/nrf24scan", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan"]
---
# NRF24 Scanner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/nrf24_scanner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / NRF24</span>
</div>

Balaye les canaux nRF24L01+ à 2,4 GHz pour découvrir les appareils sans fil actifs et consigner leurs adresses.

![Capture d'écran de NRF24 Scanner sur Flipper Zero](/pack/screens/nrf24_scanner.png)

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `NRF24` |
| **Chemin SD** | `/ext/apps/GPIO/NRF24/nrf24_scanner.fap` |
| **Auteur** | vad7 |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/vad7/nrf24scan" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Câblez un module nRF24L01+ au GPIO du Flipper : `2/A7`→MOSI, `3/A6`→MISO, `4/A4`→CSN, `5/B3`→SCK, `6/B2`→CE, `8/GND`→GND, `9/3V3`→VCC (laissez IRQ non connecté ; ajoutez un condensateur 3,3–10 µF entre VCC et GND en cas d'instabilité).
- Ouvrez `Apps → GPIO → NRF24 → NRF24 Scanner` ; il démarre en mode `sniff` à la recherche de paquets Enhanced ShockBurst valides ou bruts (charge utile RAW de 23 octets max).
- Utilisez `Up`/`Down` pour naviguer dans les menus, `Left`/`Right` pour régler les options (CRC 1/2 octets, ESB, charge min) ou la vue liste, appui court `OK` pour choisir le mode et appui long `OK` pour les actions secondaires.
- Les adresses détectées et journaux sont enregistrés en fichiers `.txt` dans `/ext/nrf24scan` et peuvent être réémis.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://github.com/vad7/nrf24scan)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/nrf24scan)
- [← Toutes les applications des packs](/fr/apps/pack/)
