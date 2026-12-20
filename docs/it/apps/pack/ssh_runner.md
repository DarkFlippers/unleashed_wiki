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

- Collega una scheda add-on ESP32-S3 + W5500 (LAN/Wi-Fi) via UART (`TX` 13 / `RX` 14).
- Apri `Apps → GPIO → ESP32 → SSH Runner`, imposta `Transport`, `Protocol`, `Auth` e `Host Key` / `Trusted Keys`, poi seleziona `Connect`.
- Salva i profili host `.conf` e gli script su scheda SD in `/ext/apps_data/ssh_runner`, oppure esegui `Link Test 1 MiB` per testare il throughput.

## Note del pacchetto

Client SSH su LAN o Wi-Fi 2,4 GHz tramite scheda add-on ESP32-S3 + W5500: host salvati, autenticazione con chiave/password, host-key pinning e script su scheda SD.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://scx.tw/links)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ssh_runner)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
