---
title: "Telink SWS"
description: "Master Telink SWire (SWS): probe, lettura RAM/registri, dump della flash SPI."
pack: extra
category: "GPIO"
appid: "telink_sws"
lastUpdated: false
original: ["https://github.com/ngxson/flipper-telink", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws"]
---
# Telink SWS

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/telink_sws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Master Telink SWire (SWS): probe, lettura RAM/registri, dump della flash SPI.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Programmers` |
| **Percorso SD** | `/ext/apps/GPIO/Programmers/telink_sws.fap` |
| **Autore** | ngxson |
| **Versione** | `0.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/telink_sws) |

## Come usarla

- Collega le linee SWS Telink TLSR ai pin GPIO `C0` (pin 16), `C1` (pin 15) e `C3` (pin 7) di Flipper più GND.
- Apri `Apps → GPIO → Programmers → Telink SWS` e usa il comando CLI `sws` per rilevare chip, leggere RAM/registri ed eseguire il dump della flash SPI.

## Note del pacchetto

Master SWire (SWS) per chip Telink TLSR: probe, lettura RAM/registri e dump della flash SPI via bitbang, pilotato dal comando CLI `sws`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/ngxson/flipper-telink)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/telink_sws)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
