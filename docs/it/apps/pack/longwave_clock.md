---
title: "Longwave Clock"
description: "Decodifica o simula segnali orari a onde lunghe."
pack: extra
category: "GPIO"
appid: "longwave_clock"
lastUpdated: false
original: ["https://github.com/flipper_longwave_clock", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_longwave_clock"]
---
# Longwave Clock

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/longwave_clock.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Decodifica o simula segnali orari a onde lunghe.

![Screenshot di Longwave Clock su Flipper Zero](/pack/screens/longwave_clock.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/longwave_clock.fap` |
| **Autore** | @m7i-org |
| **Versione** | `0.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/longwave_clock) |

## Come usarla

- Collega l'uscita di un ricevitore di segnale orario a onde lunghe a un pin dati GPIO configurabile (`A4`, `A7`, `B2`, `C0` o `C1`).
- Apri `Apps → GPIO → Longwave Clock` e configura `Data pin`, `GPIO data` e `Run mode` per decodificare o mostrare i segnali.
- Le configurazioni DCF77 e MSF sono salvate in `/ext/apps_data/longwave_clock/`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/flipper_longwave_clock)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipper_longwave_clock)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/longwave_clock)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
