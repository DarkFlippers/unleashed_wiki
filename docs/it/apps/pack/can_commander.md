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

- Collega un modulo MCP2515/CAN esterno alla UART di Flipper (`TX` 13 / `RX` 14) e a 5V (pin 1) secondo necessità.
- Apri `Apps → GPIO → CAN Commander` per configurare impostazioni e filtri di `CAN0`/`CAN1`, monitorare il traffico o iniettare byte personalizzati.
- Gestisci profili `.cfg`, configurazioni DBC e set di slot in `/ext/apps_data/can_commander/`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/MatthewKuKanich/CAN_Commander)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/can_commander)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
