---
title: "T5577 MultiWriter"
description: "Upisuje do tri EM4100 ključa na jednu T5577 oznaku, ponovno ih čita i zaključava oznaku."
pack: extra
category: "RFID"
appid: "t5577_multiwriter"
lastUpdated: false
original: ["https://github.com/Leptopt1los/t5577_multiwriter", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter"]
---
# T5577 MultiWriter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/t5577_multiwriter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">RFID</span>
</div>

Upisuje do tri EM4100 ključa na jednu T5577 oznaku, ponovno ih čita i zaključava oznaku.

![Snimka zaslona aplikacije T5577 MultiWriter na Flipper Zero](/pack/screens/t5577_multiwriter.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | RFID |
| **Putanja na SD kartici** | `/ext/apps/RFID/t5577_multiwriter.fap` |
| **Autor** | @Leptopt1los & (improved by @mishamyte) |
| **Verzija** | `0.3` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/t5577_multiwriter) |

## Kako koristiti

- Otvorite `Apps → RFID → T5577 MultiWriter` i koristite `Write first key`, `Write second key` i `Write third key` za zapis do tri EM4100 `.rfid` ključa na jedan T5577.
- Pokrenite `Check tag` za provjeru zapisanih blokova i `Test tag` za brojanje 50 okvira te potvrdu da se svi programirani ključevi emitiraju.
- Upravljajte zaštitom lozinkom putem `Password`, `Lock tag` i `Unlock tag` (napomena: čitači koji zahtijevaju uzastopne identične okvire odbit će oznake s više ključeva).

## Napomene paketa

Provjereno pisanje, provjera oznake, test čitača i lozinka autora mishamyte.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Leptopt1los/t5577_multiwriter)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/t5577_multiwriter)
- [Flipper Lab katalog](https://lab.flipper.net/apps/t5577_multiwriter)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
