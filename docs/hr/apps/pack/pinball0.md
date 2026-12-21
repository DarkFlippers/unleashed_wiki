---
title: "Pinball0"
description: "Igrivi stolni fliper s ručicama, odbojnicima i praćenjem najboljeg rezultata."
pack: extra
category: "Games"
appid: "pinball0"
lastUpdated: false
original: ["https://github.com/rdefeo/pinball0", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0"]
---
# Pinball0

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/pinball0.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Igre / Arcade</span>
</div>

Igrivi stolni fliper s ručicama, odbojnicima i praćenjem najboljeg rezultata.

![Snimka zaslona aplikacije Pinball0 na Flipper Zero](/pack/screens/pinball0.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Igre |
| **Podmapa** | `Arcade` |
| **Putanja na SD kartici** | `/ext/apps/Games/Arcade/pinball0.fap` |
| **Autor** | Roberto De Feo |
| **Verzija** | `0.5.2` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/pinball0) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/rdefeo/pinball0" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Games → Arcade → Pinball0` i odaberite stol (zadani i prilagođeni JSON stolovi nalaze se u `/apps_assets/pinball0/tables`).
- Kontrole: `OK` ispaljuje lopticu, `Left`/`Right` pokreću fliper poluge, `Back` vraća u izbornik ili izlazi, a `Up` trese stol (najviše 1/s; treći udarac izaziva tilt i gubitak loptice kada je `tilt_detect` uključen).
- Odaberite `SETTINGS` (zadnja stavka na popisu stolova) za podešavanje zvuka, LED-a, vibracije i Debug načina (`Up`/`Down` za kretanje, `OK` za prebacivanje; sprema se u `/data/.pinball0.conf`).
- Izbornik automatski izlazi nakon ~2 minute neaktivnosti radi uštede baterije.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/rdefeo/pinball0)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/pinball0)
- [Flipper Lab katalog](https://lab.flipper.net/apps/pinball0)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
