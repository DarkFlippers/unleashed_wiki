---
title: "Flipper Share IR"
description: "Izravan prijenos datoteka između Flipper uređaja putem infracrvene veze."
pack: base
category: "Infrared"
appid: "flipper_share_ir"
lastUpdated: false
original: ["https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir"]
---
# Flipper Share IR

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipper_share_ir.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Infracrveno</span>
</div>

Izravan prijenos datoteka između Flipper uređaja putem infracrvene veze.

![Snimka zaslona aplikacije Flipper Share IR na Flipper Zero](/pack/screens/flipper_share_ir.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Infracrveno |
| **Putanja na SD kartici** | `/ext/apps/Infrared/flipper_share_ir.fap` |
| **Autor** | @lomalkin |
| **Verzija** | `1.5` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/flipper_share_ir) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Na Flipperu koji prima otvorite `Apps → Infrared → Flipper Share IR` i odaberite `Receive via IR`; na pošiljatelju odaberite `Send via IR`, izaberite datoteku i pritisnite `OK`.
- Držite oba gornja IR prozorčića usmjerena jedan prema drugome; prijenos radi poludupleksno brzinom ~130 B/s do ~30 m uz optičku vidljivost bez ometajućeg okolnog IR svjetla.
- Koristi protokol s mogućnošću nastavka i vremenskim razmacima koji ne aktiviraju TV ni klima-uređaje; MD5-provjerene datoteke spremaju se u `/ext/inbox/`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/lomalkin/flipper-zero-apps/blob/-/flipper_share_ir)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/flipper_share_ir)
- [Flipper Lab katalog](https://lab.flipper.net/apps/flipper_share_ir)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
