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

![Screenshot di wM-Buster su Flipper Zero](/pack/screens/wmbuster.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/i12bp8/wmbuster" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Sensors → wM-Buster` per ascoltare passivamente contatori wireless M-Bus UE a 868 MHz (rigorosamente solo RX; usa solo su contatori di tua proprietà).
- Configura `Mode` (`T+C` predefinita decodifica sia T1 che C1, oppure `T1`/`C1`/`S1`), `Filter`, `Sort by` e `Module` in `Settings`, poi avvia `Scan`.
- Seleziona un contatore nell'elenco RSSI/pacchetti per ispezionare i valori EN 13757-3 decodificati, l'hex grezzo e le statistiche dei frame.
- Aggiungi chiavi AES-128 modalità 5 in `Keys` (o copia `keys.csv` su SD) e attiva `Log to SD` per salvare i telegrammi in `/ext/apps_data/wmbuster/` per `wmbusmeters`/`rtl_433`.
- Un CC1101 esterno opzionale si collega via `SPI` (`A7` MOSI, `A6` MISO, `B3` SCK, `A4` CS) e `5V` (`pin 1`).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/i12bp8/wmbuster)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/wmbuster)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
