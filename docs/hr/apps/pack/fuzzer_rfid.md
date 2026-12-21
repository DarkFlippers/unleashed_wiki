---
title: "RFID Fuzzer"
description: "Fuzzer alat za LF RFID čitače."
pack: base
category: "RFID"
appid: "fuzzer_rfid"
lastUpdated: false
original: ["https://github.com/DarkFlippers/Multi_Fuzzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer"]
---
# RFID Fuzzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fuzzer_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Fuzzer alat za LF RFID čitače.

![Snimka zaslona aplikacije RFID Fuzzer na Flipper Zero](/pack/screens/fuzzer_rfid.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | RFID |
| **Putanja na SD kartici** | `/ext/apps/RFID/fuzzer_rfid.fap` |
| **Autor** | gid9798 xMasterX |
| **Verzija** | `1.8` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/fuzzer_rfid) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/DarkFlippers/Multi_Fuzzer" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → RFID → RFID Fuzzer`; odaberite `125 kHz` protokol (EM4100, HIDProx, PAC/Stanley, H10301, IoProxXSF, Paradox, Indala26, Viking, Pyramid, Keri, Jablotron, Electra, Idteck, Gallagher, Nexwatch).
- Odaberite `Default Values`, `Load UIDs from file` (`.txt` u `/ext/rfidfuzzer`), `Load file` (iteracija bajtova ključa u FlipperFormat datoteci) ili `BFCustomer ID` (brute-force jednog bajta).
- Podesite vremensko kašnjenje (`TD`) i vrijeme emulacije (`EmT`) u rasponu `0.00`–`8.00s` (kratak pritisak `±0.01s`, dug pritisak `±0.10s`); izravno upravlja RFID hardverom pa vrlo niska vremena mogu spriječiti čitače da detektiraju polje.

## Napomene paketa

izvorni autori Ganapati i xMasterX.

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/rfid/fuzzer)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/DarkFlippers/Multi_Fuzzer)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/multi_fuzzer)
- [Flipper Lab katalog](https://lab.flipper.net/apps/fuzzer_rfid)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
