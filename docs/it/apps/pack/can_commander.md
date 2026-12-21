---
title: "CAN Commander"
description: "Toolkit di diagnostica e analisi bus CAN per moduli esterni MCP2515/CAN: sniffa frame, invia messaggi e ispeziona il traffico del bus."
pack: extra
category: "GPIO"
appid: "can_commander"
lastUpdated: false
original: ["https://github.com/MatthewKuKanich/CAN_Commander", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander"]
---
# CAN Commander

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/can_commander.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Toolkit di diagnostica e analisi bus CAN per moduli esterni MCP2515/CAN: sniffa frame, invia messaggi e ispeziona il traffico del bus.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/can_commander.fap` |
| **Autore** | MatthewKuKanich |
| **Versione** | `2.3` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/MatthewKuKanich/CAN_Commander" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega una scheda ESP32 CAN Commander (Rabbit Labs dual-bus oppure DIY ESP32-S3 + `SN65HVD230` per `CAN0` e opzionale `MCP2517FD`/`MCP2518FD`/`MCP2515` per `CAN1`) via UART (`TX` 13 / `RX` 14) e `5V` (pin 1).
- Apri `Apps → GPIO → CAN Commander` per configurare bus e filtri `CAN0`/`CAN1`, visualizzare dashboard live, inviare richieste OBD-II o riprodurre/iniettare frame CAN (uno strumento attivo alla volta).
- Salva impostazioni `.cfg`, profili di decodifica DBC (`.dbcprof`) e profili Smart Injection (`.injprof`) in `/ext/apps_data/can_commander/`.
- Il firmware ESP32 espone gli stessi strumenti anche tramite seriale USB o CLI TCP Wi-Fi opzionale (disattivata di default).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/MatthewKuKanich/CAN_Commander)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
