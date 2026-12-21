---
title: "Logic Analyzer"
description: "Usa Flipper Zero come analizzatore logico Openbench Logic Sniffer (OLS) in PulseView."
pack: extra
category: "GPIO"
appid: "logic_analyzer"
lastUpdated: false
original: ["https://github.com/g3gg0/flipper-logic_analyzer", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer"]
---
# Logic Analyzer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/logic_analyzer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Usa Flipper Zero come analizzatore logico Openbench Logic Sniffer (OLS) in PulseView.

![Screenshot di Logic Analyzer su Flipper Zero](/pack/screens/logic_analyzer.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/logic_analyzer.fap` |
| **Autore** | @g3gg0 |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/logic_analyzer) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/g3gg0/flipper-logic_analyzer" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega fino a 8 canali digitali (`C0` ch0, `C1` ch1, `C3` ch2, `B2` ch3, `B3` ch4, `A4` ch5, `A6` ch6, `A7` ch7) e connetti Flipper al PC via USB.
- Apri `Apps → GPIO → Testers → Logic Analyzer`, quindi aggiungi un dispositivo `Openbench Logic Sniffer (ols)` in PulseView sulla seconda porta seriale di Flipper (o avvia `pulseview -d ols:conn=/dev/ttyACM1`).
- Avvia una cattura one-shot (fino a `16,384` campioni, banda ~100 kHz; qualsiasi trigger definito scatta al cambio di segnale) e chiudi/riapri la finestra di cattura di PulseView tra un'acquisizione e l'altra.

## Note del pacchetto

Guida all'uso.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/g3gg0/flipper-logic_analyzer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/logic_analyzer)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
