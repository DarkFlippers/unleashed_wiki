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

![Screenshot di Telink SWS su Flipper Zero](/pack/screens/telink_sws.png)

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

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/ngxson/flipper-telink" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega `SWS` del target a Flipper `C0` (`pin 16`), `C1` (`pin 15`) o `C3` (`pin 7`), `VCC` del target a `3V3` (`pin 9`) e `GND` a `GND`.
- Apri `Apps → GPIO → Programmers → Telink SWS` ed esegui `sws help` sulla CLI di Flipper per vedere comandi e stato di pin/temporizzazioni.
- Inizializza un chip TLSR con `sws power on`, `sws pin c0` e `sws act`, poi identificalo con `sws id` e `sws jedec`.
- Salva dump verificati della flash SPI sulla scheda SD con comandi come `sws dump 0 0x80000 /ext/fw.bin`.

## Note del pacchetto

Master SWire (SWS) per chip Telink TLSR: probe, lettura RAM/registri e dump della flash SPI via bitbang, pilotato dal comando CLI `sws`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/ngxson/flipper-telink)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/telink_sws)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/telink_sws)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
