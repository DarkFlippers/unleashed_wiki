---
title: "[GPIO] Sentry Safe"
description: "App che sfrutta una vulnerabilità per aprire qualsiasi cassaforte elettronica Sentry Safe e Master Lock senza codice PIN tramite pin UART."
pack: base
category: "GPIO"
appid: "gpio_sentry_safe"
lastUpdated: false
original: ["https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe"]
---
# [GPIO] Sentry Safe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gpio_sentry_safe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

App che sfrutta una vulnerabilità per aprire qualsiasi cassaforte elettronica Sentry Safe e Master Lock senza codice PIN tramite pin UART.

![Screenshot di [GPIO] Sentry Safe su Flipper Zero](/pack/screens/gpio_sentry_safe.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/gpio_sentry_safe.fap` |
| **Autore** | @H4ckd4ddy & @xMasterX (ported to latest firmware) |
| **Versione** | `2.0` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/gpio_sentry_safe) |

## Come usarla

- Apri `Apps → GPIO → [GPIO] Sentry Safe` e tieni premuto `OK` per aprire la guida al cablaggio (scorri con `Up`/`Down`).
- Collega le linee UART della cassaforte ai pin GPIO di Flipper come mostrato nel menu di aiuto dell'app.
- Scegli un codice a 5 cifre (o `00000` per cancellare), seleziona `P` (Primary) o `S` (Secondary) e premi `OK` per inviare il payload di sblocco.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/apps/sentry-safe)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/H4ckd4ddy/flipperzero-sentry-safe-plugin)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/sentry_safe)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/gpio_sentry_safe)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
