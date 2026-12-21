---
title: "DAP Link"
description: "Permette di usare Flipper come sonda di debug per dispositivi ARM, implementando il protocollo CMSIS-DAP."
pack: base
category: "GPIO"
appid: "dap_link"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link"]
---
# DAP Link

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dap_link.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Permette di usare Flipper come sonda di debug per dispositivi ARM, implementando il protocollo CMSIS-DAP.

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `Programmers` |
| **Percorso SD** | `/ext/apps/GPIO/Programmers/dap_link.fap` |
| **Versione** | `1.4` |
| **Catalogo ufficiale** | [Ufficiale (OFW)](https://lab.flipper.net/apps/dap_link) |

## Come usarla

- Apri `Apps → GPIO → Programmers → DAP Link` e consulta `Help and Pinout` per collegare il target ARM in SWD/JTAG e UART opzionale.
- Configura `SWC SWD Pins`, `UART Pins` o `Swap TX RX` in base ai collegamenti della tua scheda.
- Collega Flipper al computer via USB per usarlo come sonda di debug CMSIS-DAP v1/v2 e bridge USB-UART.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dap_link)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/dap_link)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
