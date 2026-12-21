---
title: "[GPIO] Sentry Safe"
description: "Aplikacija koja iskorištava ranjivost za otvaranje elektroničkih sefova Sentry Safe i Master Lock bez PIN koda putem UART pinova."
pack: base
category: "GPIO"
appid: "gpio_sentry_safe"
lastUpdated: false
original: ["https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe"]
---
# [GPIO] Sentry Safe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_sentry_safe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Paket Base</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Aplikacija koja iskorištava ranjivost za otvaranje elektroničkih sefova Sentry Safe i Master Lock bez PIN koda putem UART pinova.

![Snimka zaslona aplikacije [GPIO] Sentry Safe na Flipper Zero](/pack/screens/gpio_sentry_safe.png)

| | |
|---|---|
| **Paket** | Paket Base |
| **Kategorija** | GPIO |
| **Putanja na SD kartici** | `/ext/apps/GPIO/gpio_sentry_safe.fap` |
| **Autor** | @H4ckd4ddy & @xMasterX (ported to latest firmware) |
| **Verzija** | `2.0` |
| **Službeni katalog** | [Objavio UFW](https://lab.flipper.net/apps/gpio_sentry_safe) |

## Kako koristiti

- Otvorite `Apps → GPIO → [GPIO] Sentry Safe` i dugo pritisnite `OK` za otvaranje vodiča za ožičenje (pomičite se tipkama `Up`/`Down`).
- Spojite UART linije sefa na Flipper GPIO kako je prikazano u izborniku pomoći unutar aplikacije.
- Odaberite 5-znamenkasti kod (ili `00000` za brisanje), odaberite `P` (Primary) ili `S` (Secondary) i pritisnite `OK` za slanje paketa za otključavanje.

## Detaljan vodič

- [Pročitajte potpuni wiki vodič za ovu aplikaciju](/hr/apps/sentry-safe)

## Kako preuzeti

<div class="ul-pack-install-box">

Predinstalirano u **zadanoj** Unleashed inačici i <span class="ul-build-tag ul-build-e">e</span> inačici. Za zasebnu instalaciju preuzmite paket Base iz izdanja [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) i kopirajte aplikaciju na svoju SD karticu.

</div>

## Poveznice

- [Izvorni repozitorij](https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin)
- [Izvor paketa (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe)
- [Flipper Lab katalog](https://lab.flipper.net/apps/gpio_sentry_safe)
- [← Sve aplikacije iz paketa](/hr/apps/pack/)
