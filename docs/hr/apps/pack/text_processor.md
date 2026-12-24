---
title: "Text processor"
description: "Stvarajte, pregledavajte i uređujte datoteke do 2 GB izravno na Flipper Zerou kao UTF-8 tekst (latinica i ćirilica) ili HEX, uz ugrađenu zaslonsku tipkovnicu."
pack: base
category: "Tools"
appid: "text_processor"
lastUpdated: false
original: ["https://github.com/Rodov/FlipperZero-Text_Processor", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor"]
---
# Text processor

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/text_processor.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">Alati / Editors</span>
</div>

Stvarajte, pregledavajte i uređujte datoteke do 2 GB izravno na Flipper Zerou kao UTF-8 tekst (latinica i ćirilica) ili HEX, uz ugrađenu zaslonsku tipkovnicu.

![Snimka zaslona aplikacije Text processor na Flipper Zero](/pack/screens/text_processor.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | Alati |
| **Podmapa** | `Editors` |
| **Putanja na SD kartici** | `/ext/apps/Tools/Editors/text_processor.fap` |
| **Autor** | @Fortunate |
| **Verzija** | `2.5` |
| **Službeni katalog** | Nije u službenom katalogu |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/Rodov/FlipperZero-Text_Processor" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Tools → Editors → Text processor`: na početnom zaslonu `Left` otvara pomoć, `OK` popis datoteka, a `Right` stvara novu datoteku (zadnja korištena mapa pamti se između pokretanja).
- Nova datoteka: odaberite mapu (`Up`/`Down` odabir, `Right` ulaz, `Left` razina više), pritisnite `OK`, upišite naziv (`.txt` je već iza kursora; obrišite tipkom `DEL` za drugi nastavak) i pritisnite `OK` na tipkovnici.
- Pregled i uređivanje: `Up`/`Down` po retku, `Left`/`Right` po stranici (držite za ubrzanje), `OK` ulazi u uređivanje/tipkanje, `Back` vraća natrag, dugi `OK` prebacuje Tekst i HEX, a dugi `Back` izlazi uz upit za spremanje.
- Tipkanje: kratak `OK` za malo slovo, dugi `OK` za veliko; `DEL` briše iza kursora (držite za brisanje ispred); gornja desna tipka mijenja `ABC` (engleski), `123` (brojke/simboli) i `АБВ` (ruski). U HEX načinu `Up`/`Down` mijenja znamenku, `Left`/`Right` je odabire, a `++` na kraju dodaje bajt.
- Ograničenja: čita datoteke do `2 GB` u dijelovima; do `8 KB` novog teksta između spremanja; ćirilica je podržana u UTF-8 sadržaju (ne u nazivima novih datoteka); promjena veličine zahtijeva slobodan prostor na SD kartici barem jednak veličini datoteke.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/Rodov/FlipperZero-Text_Processor)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/text_processor)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
