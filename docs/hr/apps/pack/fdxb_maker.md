---
title: "FDX-B Maker"
description: "Alat za izradu datoteka u FDX-B formatu za životinjske mikročipove."
pack: extra
category: "RFID"
appid: "fdxb_maker"
lastUpdated: false
original: ["https://github.com/snowsign/fdxb-maker", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker"]
---
# FDX-B Maker

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fdxb_maker.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Alat za izradu datoteka u FDX-B formatu za životinjske mikročipove.

![Snimka zaslona aplikacije FDX-B Maker na Flipper Zero](/pack/screens/fdxb_maker.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | RFID |
| **Putanja na SD kartici** | `/ext/apps/RFID/fdxb_maker.fap` |
| **Autor** | Skye Gibbs |
| **Verzija** | `1.0` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/fdxb_maker) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/snowsign/fdxb-maker" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → RFID → FDX-B Maker` i odaberite `New` ili `Edit` za izradu ili izmjenu ISO-sukladnih FDX-B `.rfid` datoteka u `/ext/lfrfid` (spremnih za zapis na `T5577` ili `EM4305` čipove).
- Postavite `Country Code` (`0`–`999` ISO 3166; `900`–`998` proizvođač, `999` test; `1000`–`1023` nestandardno) i 12-znamenkasti `National Identification Code` (`0`–`274877906943`).
- Konfigurirajte `Animal bit`, `Retagging` (`0`–`7`), `User info` (`0`–`31`), `Visual start digit` (`0`–`7`) i `RUDI bit` (ostavite `No` za standardni FDX-B).
- Koristite 3-bajtni `Data block` za prilagođene bajtove, `Off` ili `Temp` način za kodiranje temperatura od `74°F` do `125°F`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/snowsign/fdxb-maker)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fdxb-maker)
- [Flipper Lab katalog](https://lab.flipper.net/apps/fdxb_maker)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
