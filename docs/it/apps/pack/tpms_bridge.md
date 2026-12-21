---
title: "TPMS Bridge"
description: "Legge i sensori di pressione pneumatici auto (TPMS): 39 protocolli, pressione, temperatura e segnale."
pack: extra
category: "Sub-GHz"
appid: "tpms_bridge"
lastUpdated: false
original: ["https://github.com/VishovVladimir/flipper-zero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge"]
---
# TPMS Bridge

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms_bridge.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Legge i sensori di pressione pneumatici auto (TPMS): 39 protocolli, pressione, temperatura e segnale.

![Screenshot di TPMS Bridge su Flipper Zero](/pack/screens/tpms_bridge.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/Sub-GHz/Sensors/tpms_bridge.fap` |
| **Autore** | Vishov Vladimir |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/tpms_bridge) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/VishovVladimir/flipper-zero-tpms" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Sensors → TPMS Bridge` per scansionare simultaneamente 39 protocolli TPMS automobilistici tramite il CC1101.
- Visualizza i sensori rilevati con il livello di segnale sullo schermo e apri una voce per leggere pressione, temperatura e dettagli.
- I frame decodificati vengono anche inviati come JSON delimitati da riga sulla CLI USB per grafici desktop ed esportazione CSV opzionali.
- Nota: Jeep/Citroen e Schrader 3039/Subaru SMD3MA4 condividono formati di frame sovrapposti che possono alterare la scala della pressione riportata.

## Note del pacchetto

Legge i sensori di pressione pneumatici TPMS.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/VishovVladimir/flipper-zero-tpms)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/tpms_bridge)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/tpms_bridge)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
