---
title: "Scope"
description: "Osciloskop — dovedite signal na pin 16/PC0 napona od 0 V do 2,5 V i masu na pin 18/GND."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Osciloskop — dovedite signal na pin 16/PC0 napona od 0 V do 2,5 V i masu na pin 18/GND.

![Snimka zaslona aplikacije Scope na Flipper Zero](/pack/screens/flipperscope.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Autor** | anfractuosity |
| **Verzija** | `0.4` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/flipperscope) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/anfractuosity/flipperscope" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite ulazni signal (`0V` do najviše `2.5V`) na pin 16 (`PC0`), a masu na pin 18 (`GND`).
- Otvorite `Apps → GPIO → Testers → Scope`, konfigurirajte `Time period`, `Scale`, `FFT window` i `Measurement` pod `Setup`, zatim odaberite `Run`.
- Pritisnite `OK` za pauziranje/nastavak prikaza uživo; mjeri frekvenciju (Hz), min/maks/`Vpp` napon i provodi FFT spektralnu analizu.
- Spremljene `.dat` snimke sadrže sirove little-endian 16-bitne nepredznačene (`<H`) ADC uzorke pretvorive formulom `(raw / 2500) * 2.5 V`.

## Napomene paketa

Ispravke problema s furi_bus autora @xMasterX.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/anfractuosity/flipperscope)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Flipper Lab katalog](https://lab.flipper.net/apps/flipperscope)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
