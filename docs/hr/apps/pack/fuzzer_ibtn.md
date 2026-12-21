---
title: "iButton Fuzzer"
description: "Fuzzer alat za iButton čitače."
pack: base
category: "iButton"
appid: "fuzzer_ibtn"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# iButton Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_ibtn.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">iButton</span>
</div>

Fuzzer alat za iButton čitače.

![Snimka zaslona aplikacije iButton Fuzzer na Flipper Zero](/pack/screens/fuzzer_ibtn.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | iButton |
| **Putanja na SD kartici** | `/ext/apps/iButton/fuzzer_ibtn.fap` |
| **Autor** | gid9798 xMasterX |
| **Verzija** | `1.8` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/fuzzer_ibtn) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → iButton → iButton Fuzzer` i odaberite protokol (`DS1990` Dallas, `Metakom` ili `Cyfral`).
- Odaberite način napada: `Default Values` (ugrađeni popis), `Load UIDs from file` (prilagođeni `.txt` u `/ext/ibtnfuzzer`), `Load file` (iteracija bajtova ključa u FlipperFormat datoteci) ili `BFCustomer ID` (brute-force jednog bajta).
- Podesite vremensko kašnjenje (`TD`) i vrijeme emulacije (`EmT`) od `0.00` do `8.00s` (kratak pritisak `±0.01s`, dug pritisak `±0.10s`; `0.00` koristi minimalno kašnjenje veće od nule) dok prislanjate kontakte na čitač.

## Napomene paketa

izvorni autor xMasterX.

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/ibutton/fuzzer)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Flipper Lab katalog](https://lab.flipper.net/apps/fuzzer_ibtn)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
