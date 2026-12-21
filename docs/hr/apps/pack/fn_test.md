---
title: "FN Tester"
description: "Tester fiskalnih memorija (FN/FN-M) ruskih registar-blagajni."
pack: extra
category: "GPIO"
appid: "fn_test"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_fn_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test"]
---
# FN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fn_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Tester fiskalnih memorija (FN/FN-M) ruskih registar-blagajni.

![Snimka zaslona aplikacije FN Tester na Flipper Zero](/pack/screens/fn_test.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | GPIO |
| **Podmapa** | `Testers` |
| **Putanja na SD kartici** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Autor** | Igor Danilov |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/fn_test) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/polarikus/flipper-zero_fn_tester" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Spojite fiskalni pogon FN/FN-M na Flipper UART: `TX` (pin 13), `RX` (pin 14), `GND` i `+3.3V` (ili LPUART `C0`/`C1`); detekcija proširenja isključena je tijekom rada dok USB zapisivanje ostaje aktivno.
- Otvorite `Apps → GPIO → Testers → FN Tester` (odaberite EN/RU pri prvom pokretanju ili putem `Language / Язык`; sprema se u `/ext/apps_data/fn_test/settings.txt`) i po potrebi pogledajte ugrađenu shemu pinova.
- Čitajte FN serijski broj, fazu životnog ciklusa, brojeve smjena/računa, status OFD-a, verzije FFD-a, tip MGM ili produkcijski, preostalu 5-godišnju/30-dnevnu memoriju i zastavice upozorenja.
- Kretanje rezultatima: `Up`/`Down` (redovi), `Left`/`Right` (stranice ili tipke potvrde), `OK` (otvori/potvrdi) i `Back` (natrag); brisanje MGM testnog pogona (`60 16`) zahtijeva potvrdu i ne može se prekinuti (~30 s).

## Napomene paketa

Stolni tester fiskalnih memorija (FN/FN-M) ruskih blagajni putem UART-a — identitet, fiskalni status, brojači životnog vijeka i shema spajanja na zaslonu.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/polarikus/flipper-zero_fn_tester)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Flipper Lab katalog](https://lab.flipper.net/apps/fn_test)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
