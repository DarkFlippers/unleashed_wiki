---
title: "FN Tester"
description: "Tester per memorie fiscali (FN/FN-M) dei registratori di cassa russi."
pack: extra
category: "GPIO"
appid: "fn_test"
lastUpdated: false
original: ["https://github.com/polarikus/flipper-zero_fn_tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test"]
---
# FN Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fn_test.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Tester per memorie fiscali (FN/FN-M) dei registratori di cassa russi.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Autore** | Igor Danilov |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/fn_test) |

## Come usarla

- Apri `Apps → GPIO → Testers → FN Tester` e segui lo schema di cablaggio sullo schermo per collegare un'unità fiscale FN/FN-M via UART (`TX` 13 / `RX` 14) o LPUART (`C0`/`C1`).
- Ispeziona sullo schermo identità dell'unità, stato fiscale e contatori complessivi; le impostazioni vengono salvate in `/ext/apps_data/fn_test/settings.txt`.

## Note del pacchetto

Tester da banco via UART per memorie fiscali (FN/FN-M) dei registratori di cassa russi: identità, stato fiscale, contatori di durata e schema di collegamento a schermo.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/polarikus/flipper-zero_fn_tester)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/fn_test)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
