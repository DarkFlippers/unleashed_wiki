---
title: "TPMS Reader"
description: "Usa Sub-GHz e RFID per leggere o attivare sensori TPMS."
pack: extra
category: "Sub-GHz"
appid: "tpms"
lastUpdated: false
original: ["https://github.com/wosk/flipperzero-tpms", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver"]
---
# TPMS Reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/tpms.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz / Sensors</span>
</div>

Usa Sub-GHz e RFID per leggere o attivare sensori TPMS.

![Screenshot di TPMS Reader su Flipper Zero](/pack/screens/tpms.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/Sub-GHz/Sensors/tpms.fap` |
| **Autore** | @wosk |
| **Versione** | `2.0` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/tpms) |

## Come usarla

- Apri `Apps → Sub-GHz → Sensors → TPMS Reader`, scegli `Read TPMS` e imposta `Frequency:`, `Hopping:` o `Modulation:` (FSK/OOK) per ricevere i pacchetti dei sensori.
- Per i sensori fermi, scegli `Relearn` (o `Relearn 125kHz`), avvicina il retro di Flipper Zero alla valvola e premi `Right` per un impulso di risveglio a 125 kHz di 1 secondo.
- Usa `Lock Keyboard` durante il monitoraggio (`5V GPIO (pin 1)` è supportato per moduli Sub-GHz esterni).

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/wosk/flipperzero-tpms)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/tpms_receiver)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/tpms)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
