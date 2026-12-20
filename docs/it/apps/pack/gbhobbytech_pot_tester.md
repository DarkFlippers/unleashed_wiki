---
title: "Pot Tester"
description: "Testa potenziometri passivi e ne analizza la risposta elettrica."
pack: extra
category: "GPIO"
appid: "gbhobbytech_pot_tester"
lastUpdated: false
original: ["https://github.com/gbhobbytech/flipper-pot-tester", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester"]
---
# Pot Tester

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/gbhobbytech_pot_tester.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Testa potenziometri passivi e ne analizza la risposta elettrica.

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Autore** | Enlighten Tech |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

- Collega un potenziometro passivo ai pin `B2` (pin 6, pull-up), `C3` (pin 7, ADC) e GND di Flipper.
- Apri `Apps → GPIO → Testers → Pot Tester` per vedere il quadrante di posizione in tempo reale, eseguire l'analisi a 3 passaggi e identificare resistenza e curva.
- Calibra con una resistenza di riferimento; i dati di calibrazione vengono salvati in `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Note del pacchetto

Tester per potenziometri passivi (pull-up PB2 + ADC PC3): quadrante di posizione in tempo reale, analisi sweep in 3 passaggi, identificazione resistenza/curva e calibrazione con resistore di riferimento.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/gbhobbytech/flipper-pot-tester)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
