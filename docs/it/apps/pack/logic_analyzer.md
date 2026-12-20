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

- Collega fino a 8 canali digitali (`C0` come canale 0, `C1` come canale 1, fino ad `A7` come canale 7) e connetti Flipper al computer via USB.
- Apri `Apps → GPIO → Testers → Logic Analyzer`, poi aggiungi un dispositivo `Openbench Logic Sniffer (ols)` in PulseView sulla seconda porta seriale di Flipper.
- Avvia un'acquisizione single-shot (fino a 16.384 campioni) in PulseView; riapri la finestra di cattura tra una sessione e l'altra se necessario.

## Note del pacchetto

Guida all'uso.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/g3gg0/flipper-logic_analyzer)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/logic_analyzer)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/logic_analyzer)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
