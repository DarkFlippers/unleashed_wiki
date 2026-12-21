---
title: "Volt Probe"
description: "Voltmetar, ispitivač osigurača i naponska sonda za Flipper Zero GPIO. ADC 0–2,048 V izravno, x6/x11 s vanjskim djeliteljem. Ispitivanje osigurača provjerava samo prisutnost napona, ne otpor u ohmima. Testirano na stvarnom hardveru."
pack: extra
category: "GPIO"
appid: "volt_probe"
lastUpdated: false
original: ["https://github.com/Leeak82/Volt-Probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe"]
---
# Volt Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/volt_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Voltmetar, ispitivač osigurača i naponska sonda za Flipper Zero GPIO. ADC 0–2,048 V izravno, x6/x11 s vanjskim djeliteljem. Ispitivanje osigurača provjerava samo prisutnost napona, ne otpor u ohmima. Testirano na stvarnom hardveru.

![Snimka zaslona aplikacije Volt Probe na Flipper Zero](/pack/screens/volt_probe.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/volt_probe.fap` |
| **Autor** | Anthony Lee |
| **Verzija** | `1.0` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Leeak82/Volt-Probe" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → GPIO → Testers → Volt Probe` i najprije pročitajte `Wiring & Safety`; testirajte na poznatom izvoru (npr. 1.5 V AA baterija na `x1` `PA7`) prije upotrebe u vozilu.
- U `Voltmeter` tipkama `Up`/`Down` odaberite mjerni pin (`PA7`/`2`, `PA6`/`3`, `PA4`/`4`, `PC3`/`7`, `PC1`/`15`, `PC0`/`16`), `Left`/`Right` za raspon i `OK` za zadržavanje očitanja.
- Rasponi: `x1` izravno (`0`–`2.048 V`, nikada ne prelazite `3.3 V` na pinu), `x6` (djelilo `10k`+`2k`, ~`12.29 V`), `x11` (`10k`+`1k`, ~`22.53 V`).
- Za `Fuse Tester` (napajanje ISKLJUČENO, osigurač izoliran) spojite `3V3` (`pin 9`) → `1k` → osigurač → `PA7` (`pin 2`) uz `10k` pulldown na `GND` (provjera napona, ne oma).
- Koristite `Power Probe` samo za izlaze niske struje `5V`/`3.3V`/`PB2` (pinovi od 3.3V najviše 20 mA; ne može pogoniti motore ni žarulje).

## Napomene paketa

GPIO voltmetar (0–2,048 V izravno, djelitelj x6/x11), ispitivač osigurača i naponska sonda 5 V / 3,3 V / PB2 + ispravci izlaza, ADC/GPIO i korisničkog sučelja.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Leeak82/Volt-Probe)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
