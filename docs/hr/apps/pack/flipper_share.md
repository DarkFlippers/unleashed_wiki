---
title: "Flipper Share"
description: "Izravan prijenos datoteka između Flipper uređaja putem Sub-GHz veze."
pack: base
category: "Sub-GHz"
appid: "flipper_share"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share"]
---
# Flipper Share

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Izravan prijenos datoteka između Flipper uređaja putem Sub-GHz veze.

![Snimka zaslona aplikacije Flipper Share na Flipper Zero](/pack/screens/flipper_share.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Sub-GHz |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/flipper_share.fap` |
| **Autor** | @lomalkin |
| **Verzija** | `1.5` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/flipper_share) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Na Flipperu koji prima otvorite `Apps → Sub-GHz → Flipper Share` i odaberite `Receive`; na pošiljatelju odaberite `Send`, izaberite datoteku i pritisnite `OK`.
- Prenosi bilo koju datoteku bez dodatnog hardvera putem ugrađenog CC1101 brzinom od ~700 B/s pomoću protokola s nastavkom prijenosa i provjerom cjelovitosti; podržava emitiranje tako da više primatelja može preuzimati istovremeno.
- Pričekajte završetak MD5 provjere; primljene datoteke spremaju se u `/ext/inbox/`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share)
- [Flipper Lab katalog](https://lab.flipper.net/apps/flipper_share)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
