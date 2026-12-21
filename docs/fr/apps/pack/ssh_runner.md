---
title: "SSH Runner"
description: "Exécute des commandes SSH et des scripts sur carte SD via une carte d'extension ESP32-S3 + W5500 (LAN/Wi-Fi)."
pack: extra
category: "GPIO"
appid: "ssh_runner"
lastUpdated: false
original: ["https://scx.tw/links", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner"]
---
# SSH Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssh_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pack Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Exécute des commandes SSH et des scripts sur carte SD via une carte d'extension ESP32-S3 + W5500 (LAN/Wi-Fi).

| | |
|---|---|
| **Pack** | Pack Extra |
| **Catégorie** | GPIO |
| **Sous-dossier** | `ESP32` |
| **Chemin SD** | `/ext/apps/GPIO/ESP32/ssh_runner.fap` |
| **Auteur** | SeanChangX |
| **Version** | `0.3` |
| **Catalogue officiel** | Absent du catalogue officiel |

## Utilisation

<p class="ul-pack-manual-src">Instructions résumées depuis la <a href="https://github.com/SeanChangX/flipper-ssh-runner" target="_blank" rel="noopener">documentation officielle du dépôt</a>.</p>

- Connectez un module ESP32-S3 + W5500 (ou Waveshare ESP32-S3-ETH) exécutant le firmware SSH Runner via UART (`TX` broche 13 / `RX` broche 14).
- Ouvrez `Apps → GPIO → ESP32 → SSH Runner` et réglez Ethernet ou Wi-Fi 2,4 GHz (`Transport`, DHCP/statique), `Auth` et l'épinglage `Host Key` (`prompt`/`strict`/`off`).
- Authentifiez-vous par mot de passe ou clés Ed25519/ECDSA/RSA (générées sur l'appareil ou depuis la SD) et exécutez commandes ponctuelles, commandes enregistrées ou scripts SD.
- Stockez profils `.conf` et scripts dans `/ext/apps_data/ssh_runner` (ou éditez via le compagnon USB `sshrunner`) ; lancez `Link Test 1 MiB` pour mesurer le débit.

## Notes du pack

Client SSH sur LAN ou Wi-Fi 2,4 GHz via une carte d'extension ESP32-S3 + W5500 : hôtes enregistrés, authentification par clé/mot de passe, épinglage de clé d'hôte et scripts sur carte SD.

## Comment l'obtenir

<div class="ul-pack-install-box">

Préinstallée dans le build Unleashed <span class="ul-build-tag ul-build-e">e</span>. Pour l'ajouter à un build **par défaut** ou <span class="ul-build-tag ul-build-c">c</span>, téléchargez le pack Extra depuis les releases de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) et copiez l'application sur votre carte SD.

</div>

## Liens

- [Dépôt d'origine](https://scx.tw/links)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Toutes les applications des packs](/fr/apps/pack/)
