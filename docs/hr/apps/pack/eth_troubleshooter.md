---
title: "[W5500] Ethernet"
description: "Testirajte Ethernet vezu pomoću modula W5500 i Flippera."
pack: extra
category: "GPIO"
appid: "eth_troubleshooter"
lastUpdated: false
original: ["https://github.com/xMasterX/all-the-plugins", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter"]
---
# [W5500] Ethernet

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/eth_troubleshooter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Testirajte Ethernet vezu pomoću modula W5500 i Flippera.

![Snimka zaslona aplikacije [W5500] Ethernet na Flipper Zero](/pack/screens/eth_troubleshooter.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/eth_troubleshooter.fap` |
| **Autor** | @karasevia & @arag0re & @xMasterX |
| **Verzija** | `1.2` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/eth_troubleshooter) |

## Kako koristiti

- Spojite modul W5500 Lite na GPIO: MOSI→`A7`(2), MISO→`A6`(3), CS→`A4`(4), SCK→`B3`(5), RST→`C3`(7), 3V3→pin 9, GND→pin 8/11.
- Priključite RJ45 kabel i otvorite `Apps → GPIO → Testers → [W5500] Ethernet` za postavljanje MAC adrese, traženje DHCP IP adrese i pinganje računala.
- Konfiguracija i zapisi spremaju se kao `.txt` datoteke u `/ext/apps_data/eth_troubleshooter/`.

## Napomene paketa

s ispravcima autora arag0re (detalji u ReadMe) + SPI i UI ispravci autora @xMasterX.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/xMasterX/all-the-plugins)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/eth_troubleshooter)
- [Flipper Lab katalog](https://lab.flipper.net/apps/eth_troubleshooter)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
