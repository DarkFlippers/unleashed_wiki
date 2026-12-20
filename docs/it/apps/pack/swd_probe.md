---
title: "SWD Probe"
description: "Sonda ARM SWD (Single Wire Debug)."
pack: base
category: "GPIO"
appid: "swd_probe"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-swd_probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe"]
---
# SWD Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/swd_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Sonda ARM SWD (Single Wire Debug).

![Screenshot di SWD Probe su Flipper Zero](/pack/screens/swd_probe.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `Programmers` |
| **Percorso SD** | `/ext/apps/GPIO/Programmers/swd_probe.fap` |
| **Autore** | @g3gg0 & (fixes by @xMasterX) |
| **Versione** | `1.4` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/swd_probe) |

## Come usarla

- Collega `GND` di Flipper alla scheda target e collega due puntali a due pin qualsiasi del connettore GPIO di Flipper.
- Apri `Apps → GPIO → Programmers → SWD Probe` e tocca i pad di test sul target finché Flipper non emette un bip su una risposta SWD valida.
- Leggi direttamente sullo schermo il pinout SWD rilevato e il registro ID del chip.

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/g3gg0/flipper-swd_probe)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/swd_probe)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
