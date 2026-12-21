---
title: "SSH Runner"
description: "Esegue comandi SSH e script dalla scheda SD tramite una scheda add-on ESP32-S3 + W5500 (LAN/Wi-Fi)."
pack: extra
category: "GPIO"
appid: "ssh_runner"
lastUpdated: false
original: ["https://scx.tw/links", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner"]
---
# SSH Runner

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ssh_runner.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / ESP32</span>
</div>

Esegue comandi SSH e script dalla scheda SD tramite una scheda add-on ESP32-S3 + W5500 (LAN/Wi-Fi).

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `ESP32` |
| **Percorso SD** | `/ext/apps/GPIO/ESP32/ssh_runner.fap` |
| **Autore** | SeanChangX |
| **Versione** | `0.3` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/SeanChangX/flipper-ssh-runner" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo ESP32-S3 + W5500 (o Waveshare ESP32-S3-ETH) con firmware SSH Runner via UART (`TX` pin 13 / `RX` pin 14).
- Apri `Apps → GPIO → ESP32 → SSH Runner` e configura Ethernet o Wi-Fi 2.4 GHz (`Transport`, DHCP/statico), `Auth` e pinning `Host Key` (`prompt`/`strict`/`off`).
- Autenticati con password o chiavi Ed25519/ECDSA/RSA (generate sul dispositivo o da SD) ed esegui one-liner, comandi salvati o script SD.
- Salva profili host `.conf` e script in `/ext/apps_data/ssh_runner` (oppure modificali con il tool USB `sshrunner`); esegui `Link Test 1 MiB` per il throughput.

## Note del pacchetto

Client SSH su LAN o Wi-Fi 2,4 GHz tramite scheda add-on ESP32-S3 + W5500: host salvati, autenticazione con chiave/password, host-key pinning e script su scheda SD.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://scx.tw/links)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
