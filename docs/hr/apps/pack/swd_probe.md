---
title: "SWD Probe"
description: "ARM SWD (Single Wire Debug) sonda."
pack: base
category: "GPIO"
appid: "swd_probe"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-swd_probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe"]
---
# SWD Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/swd_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

ARM SWD (Single Wire Debug) sonda.

![Snimka zaslona aplikacije SWD Probe na Flipper Zero](/pack/screens/swd_probe.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Podmapa** | `Programmers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Programmers/swd_probe.fap` |
| **Autor** | @g3gg0 & (fixes by @xMasterX) |
| **Verzija** | `1.4` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/swd_probe) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/g3gg0/flipper-swd_probe" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite Flipper `GND` na ciljnu ploču i pričvrstite dvije ispitne sonde na bilo koja dva pina Flipper GPIO konektora.
- Otvorite `Apps → GPIO → Programmers → SWD Probe` i dodirujte ispitne točke ploče dok Flipper ne zapisti i prikaže otkriveni SWD raspored pinova i ID registar čipa.
- Za automatizaciju postavite `.swd` skripte u `/sd/swd/` pomoću naredbi kao što su `apscan`, `apselect`, `mem_dump`, `mem_write`, `swd_clock_delay` i `block_size` (`4`–`4096`).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/g3gg0/flipper-swd_probe)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/swd_probe)
- [Flipper Lab katalog](https://lab.flipper.net/apps/swd_probe)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
