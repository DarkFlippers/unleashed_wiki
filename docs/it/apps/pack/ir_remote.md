---
title: "IR Remote"
description: "Associa qualsiasi tasto di un telecomando IR ai pulsanti del D-pad di Flipper Zero, offrendo un modo alternativo per usarlo come telecomando IR."
pack: extra
category: "Infrared"
appid: "ir_remote"
lastUpdated: false
original: ["https://github.com/Hong5489/ir_remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote"]
---
# IR Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Infrarossi</span>
</div>

Associa qualsiasi tasto di un telecomando IR ai pulsanti del D-pad di Flipper Zero, offrendo un modo alternativo per usarlo come telecomando IR.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Percorso SD** | `/ext/apps/Infrared/ir_remote.fap` |
| **Autore** | @Hong5489 & @friebel & @d4ve10 |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Posiziona i file `.txt` di mappatura dei pulsanti in `/ext/infrared/remote` sulla scheda SD.
- Apri `Apps → Infrared → IR Remote`, scegli una mappatura e premi o tieni premuti i tasti del D-pad per inviare i segnali IR/RAW associati.
- Supporta l'alimentazione 5V GPIO (`pin 1`) quando si usa un emettitore IR esterno.

## Note del pacchetto

miglioramenti di friebel: opzione Hold e supporto RAW di d4ve10.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/Hong5489/ir_remote)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
