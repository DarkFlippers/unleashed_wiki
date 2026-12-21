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

![Screenshot di Pot Tester su Flipper Zero](/pack/screens/gbhobbytech_pot_tester.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/gbhobbytech_pot_tester.fap` |
| **Autore** | Enlighten Tech |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/gbhobbytech/flipper-pot-tester" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un potenziometro isolato e non alimentato al pin `6` (`PB2`, estremo/VCC), pin `7` (`PC3`, cursore) e pin `8` (`GND`, estremo/GND): non applicare mai tensioni esterne né collegare moduli alimentati o digitali.
- Apri `Apps → GPIO → Testers → Pot Tester` e premi due volte `OK` nel menu principale per la guida al cablaggio (`Left`/`Right` scorrono l'aiuto).
- Scegli `Live Test` (acquisisce i finecorsa, posizione/ADC live; tieni `OK` per ricalibrare), `Sweep Analysis` (3 rotazioni regolari da 3–5 s per individuare zone difettose) o `Identify Pot` (finecorsa + punto medio per resistenza/curva).
- Per `Calibration`, scollega il potenziometro, collega una resistenza da `4.7`, `10`, `22` o `47 kΩ` tra i pin `6`+`7` (uniti) e il pin `8` e acquisisci; salva in `/ext/apps_data/gbhobbytech_pot_tester/calibration.bin`.

## Note del pacchetto

Tester per potenziometri passivi (pull-up PB2 + ADC PC3): quadrante di posizione in tempo reale, analisi sweep in 3 passaggi, identificazione resistenza/curva e calibrazione con resistore di riferimento.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/gbhobbytech/flipper-pot-tester)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/gbhobbytech_pot_tester)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
