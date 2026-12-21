---
title: "Enhanced Sub-Ghz Chat"
description: "Slanje tekstualnih poruka putem Sub-GHz radija drugim Flipper uređajima."
pack: extra
category: "Sub-GHz"
appid: "esubghz_chat"
lastUpdated: false
original: ["https://github.com/twisted-pear/esubghz_chat", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat"]
---
# Enhanced Sub-Ghz Chat

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/esubghz_chat.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Slanje tekstualnih poruka putem Sub-GHz radija drugim Flipper uređajima.

![Snimka zaslona aplikacije Enhanced Sub-Ghz Chat na Flipper Zero](/pack/screens/esubghz_chat.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Sub-GHz |
| **Putanja na SD kartici** | `/ext/apps/Sub-GHz/esubghz_chat.fap` |
| **Autor** | @twisted-pear & @xMasterX & more in ReadMe |
| **Verzija** | `1.6` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/esubghz_chat) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/twisted-pear/esubghz_chat" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Sub-GHz → Enhanced Sub-Ghz Chat`, odaberite način ključa (`No encryption`, `Password`, `Hex Key`, `Generate Key` ili `Read Key from NFC`) i unesite frekvenciju u `Hz`.
- Unesite poruku (ili ostavite prazno za izravno otvaranje prikaza chata); pritisnite `Back` za ponovni unos i `Right` za prikaz heksadecimalnog ključa ili dijeljenje putem NFC-a s drugim Flipperom.
- U prikazu chata držite `OK` za zaključavanje tipkovnice i brzo pritisnite `Back` tri puta za otključavanje (`5V GPIO` pin 1 podržan za vanjske RF module).
- U načinu `No encryption` aplikacija surađuje s ugrađenim CLI Sub-GHz chatom Flippera (u chatu će se prikazivati sirovi CLI escape nizovi).

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/twisted-pear/esubghz_chat)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/esubghz_chat)
- [Flipper Lab katalog](https://lab.flipper.net/apps/esubghz_chat)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
