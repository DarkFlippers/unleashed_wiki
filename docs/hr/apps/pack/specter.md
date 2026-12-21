---
title: "Specter"
description: "Protunadzorni alat za pretragu: pasivno otkriva aktivna 13,56 MHz polja NFC čitača i skimmere u blizini (skriveni POS skimmeri, neovlašteni čitači vrata) pomoću ugrađenog NFC čipa."
pack: extra
category: "NFC"
appid: "specter"
lastUpdated: false
original: ["https://github.com/at0m-b0mb/Specter-FlipperZero", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter"]
---
# Specter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/specter.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Protunadzorni alat za pretragu: pasivno otkriva aktivna 13,56 MHz polja NFC čitača i skimmere u blizini (skriveni POS skimmeri, neovlašteni čitači vrata) pomoću ugrađenog NFC čipa.

![Snimka zaslona aplikacije Specter na Flipper Zero](/pack/screens/specter.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | NFC |
| **Putanja na SD kartici** | `/ext/apps/NFC/specter.fap` |
| **Autor** | at0m-b0mb |
| **Verzija** | `3.1.1` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/specter) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/at0m-b0mb/Specter-FlipperZero" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → NFC → Specter` za pasivno otkrivanje aktivnih 13.56 MHz NFC polja bez odašiljanja.
- Odaberite `Sweep` za precizno lociranje čitača, `Fingerprint` za klasifikaciju njegovog ponašanja, `Site Survey` za provjeru prostorije ili `Watch Mode` za nadzor bez nadzora.
- Podesite `Sensitivity`, `Survey time`, `Meter scale` i upozorenja (`Sound`, `Vibrate`, `LED`, `Stealth`) prema svom okruženju.
- Uključite `Save findings` za zapisivanje detekcija u `/ext/apps_data/specter/logbook.csv` i `logbook.txt`, ili ih obrišite putem `Clear logbook...`.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/at0m-b0mb/Specter-FlipperZero)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/specter)
- [Flipper Lab katalog](https://lab.flipper.net/apps/specter)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
