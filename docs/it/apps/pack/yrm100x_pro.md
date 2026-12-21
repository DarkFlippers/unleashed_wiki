---
title: "YRM100X_PRO"
description: "Toolkit RFID UHF per lettura, scrittura, clonazione e gestione tag."
pack: extra
category: "GPIO"
appid: "yrm100x_pro"
lastUpdated: false
original: ["https://github.com/AlexeySmirnov74/YRM100X_PRO", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro"]
---
# YRM100X_PRO

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/yrm100x_pro.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Toolkit RFID UHF per lettura, scrittura, clonazione e gestione tag.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `UHF` |
| **Percorso SD** | `/ext/apps/GPIO/UHF/yrm100x_pro.fap` |
| **Autore** | @AlexeySmirnov74 |
| **Versione** | `1.7` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/yrm100x_pro) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/AlexeySmirnov74/YRM100X_PRO" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo UHF YRM100/YRM100X tramite USART a 5 fili (`TX`/`RX` incrociati su `pin 13`/`14`, `VCC` su `pin 1` `5V`).
- Apri `Apps → GPIO → UHF → YRM100X_PRO`, imposta le opzioni del lettore in `Configure` ed esegui `Read (Single)`, `Read (Multi)`, `Read Full` o `Read Forever`.
- Usa `Get Info Bank on Tag`, `Check TAG Rewritable` e `Saved Dumps` (`/ext/apps_data/yrm100x_pro/`) per ispezionare, modificare, bloccare, disattivare (kill) o clonare selettivamente i banchi EPC, TID, User e Reserved.
- Esegui `Test UMI Auto` per apprendere marcatori reversibili `PC3000`/`PC3400` sui modelli TID supportati; Clone verifica le dimensioni dei banchi target, controlla le scritture e ripristina in caso di errore.

## Note del pacchetto

Toolkit RFID UHF per lettura, scrittura, clonazione, blocco (lock) e disattivazione (kill) per il modulo YRM100X.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/AlexeySmirnov74/YRM100X_PRO)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/yrm100x_pro)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/yrm100x_pro)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
