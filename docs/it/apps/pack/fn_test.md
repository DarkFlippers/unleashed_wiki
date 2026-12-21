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

![Screenshot di FN Tester su Flipper Zero](/pack/screens/fn_test.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/fn_test.fap` |
| **Autore** | Igor Danilov |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/fn_test) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/polarikus/flipper-zero_fn_tester" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un modulo fiscale FN/FN-M alla UART di Flipper: `TX` (pin 13), `RX` (pin 14), `GND` e `+3.3V` (oppure LPUART `C0`/`C1`); il rilevamento espansioni è disattivato in esecuzione mentre il logging USB resta attivo.
- Apri `Apps → GPIO → Testers → FN Tester` (scegli EN/RU al primo avvio o da `Language / Язык`; salvato in `/ext/apps_data/fn_test/settings.txt`) e consulta lo schema pinout integrato se necessario.
- Leggi seriale FN, stato del ciclo di vita, numeri di turno/scontrino, stato OFD, versioni FFD, tipo MGM o produzione, memoria residua 5 anni/30 giorni e flag di avviso.
- Naviga i risultati con `Up`/`Down` (righe), `Left`/`Right` (pagine o pulsanti di conferma), `OK` (apri/conferma) e `Back` (indietro); la cancellazione di un drive di test MGM (`60 16`) richiede conferma e non è interrompibile (~30 s).

## Note del pacchetto

Tester da banco via UART per memorie fiscali (FN/FN-M) dei registratori di cassa russi: identità, stato fiscale, contatori di durata e schema di collegamento a schermo.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/polarikus/flipper-zero_fn_tester)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fn_test)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/fn_test)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
