---
title: "AVR Flasher"
description: "Applicazione per programmare microcontrollori AVR."
pack: base
category: "GPIO"
appid: "avr_isp"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/avr_isp_programmer"]
---
# AVR Flasher

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/avr_isp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Applicazione per programmare microcontrollori AVR.

![Screenshot di AVR Flasher su Flipper Zero](/pack/screens/avr_isp.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `Programmers` |
| **Percorso SD** | `/ext/apps/GPIO/Programmers/avr_isp.fap` |
| **Versione** | `1.5` |
| **Catalogo ufficiale** | [Ufficiale (OFW)](https://lab.flipper.net/apps/avr_isp) |

## Come usarla

- Apri `Apps → GPIO → Programmers → AVR Flasher` e controlla `Wiring` per il pinout ISP esatto prima di collegare il chip AVR.
- Usa `Dump AVR` per fare il backup della memoria del chip, `Flash AVR` per scrivere il firmware dalla scheda SD o `ISP Programmer` per il flashing da PC.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/avr_isp_programmer)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/avr_isp)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
