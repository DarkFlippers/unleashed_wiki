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

- Connectez une carte d'extension ESP32-S3 + W5500 (LAN/Wi-Fi) via UART (`TX` 13 / `RX` 14).
- Ouvrez `Apps → GPIO → ESP32 → SSH Runner`, définissez `Transport`, `Protocol`, `Auth` et `Host Key` / `Trusted Keys`, puis sélectionnez `Connect`.
- Enregistrez les profils d'hôtes `.conf` et scripts de carte SD dans `/ext/apps_data/ssh_runner`, ou lancez `Link Test 1 MiB` pour tester le débit.

## Notes du pack

Client SSH sur LAN ou Wi-Fi 2,4 GHz via une carte d'extension ESP32-S3 + W5500 : hôtes enregistrés, authentification par clé/mot de passe, épinglage de clé d'hôte et scripts sur carte SD.

## Comment l'obtenir

Préinstallée dans le build Unleashed e. Pour l'ajouter à un build par défaut ou c, téléchargez le pack Extra depuis les releases de xMasterX/all-the-plugins et copiez l'application sur votre carte SD.

## Liens

- [Dépôt d'origine](https://scx.tw/links)
- [Source du pack (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Toutes les applications des packs](/fr/apps/pack/)
