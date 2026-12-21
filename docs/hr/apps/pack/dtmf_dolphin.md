---
title: "DTMF Dolphin"
description: "DTMF (Dual-Tone Multi-Frequency) birač, Bluebox i Redbox."
pack: base
category: "Tools"
appid: "dtmf_dolphin"
lastUpdated: false
original: ["https://github.com/litui/dtmf_dolphin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin"]
---
# DTMF Dolphin

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dtmf_dolphin.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Alati</span>
</div>

DTMF (Dual-Tone Multi-Frequency) birač, Bluebox i Redbox.

![Snimka zaslona aplikacije DTMF Dolphin na Flipper Zero](/pack/screens/dtmf_dolphin.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Alati |
| **Putanja na SD kartici** | `/ext/apps/Tools/dtmf_dolphin.fap` |
| **Autor** | @litui & @xMasterX |
| **Verzija** | `1.4` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/dtmf_dolphin) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/litui/dtmf_dolphin" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Tools → DTMF Dolphin` i odaberite `Dialer`, `Bluebox`, `Redbox (US)`/`(UK)`/`(CA)` ili `Misc`.
- Koristite D-pad i `OK` za reprodukciju tonskih nizova putem zvučnika Flippera ili GPIO `A6` (pin 3).
- Hardverska napomena: ton od `2600 Hz` izlazi za ~`33 Hz` više zbog ograničenja stope uzorkovanja, a PWM zujalica Flippera narušava čistoću sinusoide pa strogi DTMF dekoderi možda neće prepoznati zvuk sa zvučnika.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/litui/dtmf_dolphin)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/dtmf_dolphin)
- [Flipper Lab katalog](https://lab.flipper.net/apps/dtmf_dolphin)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
