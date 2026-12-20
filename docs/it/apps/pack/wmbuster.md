---
title: "wM-Buster"
description: "Ascoltatore EU wM-Bus (solo RX): T1/C1/T+C/S1, AES-128 modalità 5, OMS DIF/VIF, driver dei produttori."
pack: extra
category: "Sub-GHz"
appid: "wmbuster"
lastUpdated: false
original: ["https://github.com/i12bp8/wmbuster", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster"]
---
# wM-Buster

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/wmbuster.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Ascoltatore EU wM-Bus (solo RX): T1/C1/T+C/S1, AES-128 modalità 5, OMS DIF/VIF, driver dei produttori.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/Sub-GHz/Sensors/wmbuster.fap` |
| **Autore** | wm-buster |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Apri `Apps → Sub-GHz → Sensors → wM-Buster`, imposta `Mode` (T1/C1/T+C/S1), `Filter`, `Sort by` e `Module` in `Settings`, poi esegui `Scan` (solo RX).
- Aggiungi chiavi AES-128 modalità 5 in `Keys` e attiva `Log to SD` per salvare le catture in `/ext/apps_data/wmbuster`.
- Opzionalmente collega una radio esterna via `SPI (A7 MOSI / A6 MISO / B3 SCK / A4 CS)` con `5V GPIO (pin 1)`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/i12bp8/wmbuster)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
