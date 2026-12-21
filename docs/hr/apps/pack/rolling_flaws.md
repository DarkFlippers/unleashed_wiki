---
title: "Subghz Rolling Flaws"
description: "Prijamnik promjenjivih kodova (verzija 1.5), namijenjen učenju o ranjivostima rolling code sustava."
pack: base
category: "Sub-GHz"
appid: "rolling_flaws"
lastUpdated: false
original: ["https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws"]
---
# Subghz Rolling Flaws

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/rolling_flaws.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Prijamnik promjenjivih kodova (verzija 1.5), namijenjen učenju o ranjivostima rolling code sustava.

![Snimka zaslona aplikacije Subghz Rolling Flaws na Flipper Zero](/pack/screens/rolling_flaws.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Sub-GHz |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/rolling_flaws.fap` |
| **Autor** | CodeAllNight & jamisonderek |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → Subghz Rolling Flaws` (edukativni simulator promjenjivih kodova) i otvorite `Config` za podešavanje opcija `Frequency`, `Protocol`, `Replay attack`, `Window [next]` i `Window [future]`.
- Odaberite `Sync Remote` za uparivanje testnog daljinskog upravljača, zatim koristite `Receive Signals` za ispitivanje ranjivosti Replay, Cloning, Window-Next, Future (2 susjedna koda), Rollback, KGB i ENC00 KeeLoq.
- Koristite `Transmit Signal` ili `Reset count to 0` između scenarija učenja.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/jamisonderek/flipper-zero-tutorials/tree/main/subghz/apps/rolling-flaws)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/rolling_flaws)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
