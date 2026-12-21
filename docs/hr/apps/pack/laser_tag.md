---
title: "Laser Tag"
description: "Igra Laser Tag za Flipper Zero."
pack: extra
category: "Games"
appid: "laser_tag"
lastUpdated: false
original: ["https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game"]
---
# Laser Tag

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/laser_tag.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paket Extra</span>
  <span class="ul-pack-cat-pill">Igre / Arcade</span>
</div>

Igra Laser Tag za Flipper Zero.

![Snimka zaslona aplikacije Laser Tag na Flipper Zero](/pack/screens/laser_tag.png)

| | |
|---|---|
| **Paket** | Paket Extra |
| **Kategorija** | Igre |
| **Podmapa** | `Arcade` |
| **Putanja na SD kartici** | `/ext/apps/Games/Arcade/laser_tag.fap` |
| **Autor** | @RocketGod-git & @jamisonderek |
| **Verzija** | `2.3` |
| **Službeni katalog** | [Objavio autor](https://lab.flipper.net/apps/laser_tag) |

## Kako koristiti

<p class="ul-pack-manual-src">Upute za korištenje sažete iz <a href="https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag" target="_blank" rel="noopener">izvorne dokumentacije</a>.</p>

- Otvorite `Apps → Games → Arcade → Laser Tag` na svim Flipperima koji sudjeluju i pritisnite `Left`/`Right` za odabir Crvenog ili Plavog tima.
- Usmjerite IR primopredajnik prema protivnicima i pritisnite `OK` za pucanje, pritisnite `Down` za punjenje kada ostanete bez streljiva te `Back` za izlaz.
- Priključite ili zamijenite vanjski GPIO IR odašiljač (npr. Rabbit Labs Masta-Blasta na `5V` pin 1 / `A7` pin 2) u bilo kojem trenutku tijekom igre za promjenu oružja.
- Skenirajte `T5577`/`EM4100` RFID oznake za streljivo: `13 37 00 FD 0A` (univerzalno), `13 37 A1 FD 0A` (Crveni) ili `13 37 B2 FD 0A` (Plavi) — promijenite zadnji bajt za prilagodbu količine punjenja.

## Napomene paketa

Radi putem infracrvene (IR) veze.

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u Unleashed <span class="ul-build-tag ul-build-e">e</span> inačici. Za dodavanje u **zadanu** ili <span class="ul-build-tag ul-build-c">c</span> inačicu preuzmite paket Extra iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/RocketGod-Git/Flipper-Zero-Laser-Tag)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/laser_tag_game)
- [Flipper Lab katalog](https://lab.flipper.net/apps/laser_tag)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
