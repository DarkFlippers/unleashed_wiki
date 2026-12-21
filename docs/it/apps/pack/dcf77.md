---
title: "DCF77 Transmitter"
description: "Laboratorio emulatore di orologi radiocontrollati con DCF77, MSF, WWVB, JJY e altri, più numerose funzioni di debug."
pack: extra
category: "Tools"
appid: "dcf77"
lastUpdated: false
original: ["https://github.com/arha/flipper-dcf77", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77"]
---
# DCF77 Transmitter

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Strumenti / Clocks</span>
</div>

Laboratorio emulatore di orologi radiocontrollati con DCF77, MSF, WWVB, JJY e altri, più numerose funzioni di debug.

![Screenshot di DCF77 Transmitter su Flipper Zero](/pack/screens/dcf77.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Strumenti |
| **Sottocartella** | `Clocks` |
| **Percorso SD** | `/ext/apps/Tools/Clocks/dcf77.fap` |
| **Autore** | @arha |
| **Versione** | `2.0` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/dcf77) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/arha/flipper-dcf77" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → Clocks → DCF77 Transmitter`, scegli un protocollo (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` o `HBG`) in `Signal & LF` e seleziona `Start`.
- Usa `Advanced` per `Time warp` (pausa, inversione o scala minuti per secondo reale), `Tx Ratio` (frame `x/y` per simulare scarsa ricezione) o frequenza LF personalizzata (`20–200 kHz`).
- La portata LF interna a `77.5 kHz` è molto bassa: prova `125 kHz` (frequenza di risonanza di Flipper) vicino all'orologio, oppure collega una barra di ferrite sintonizzata o un driver a transistor all'uscita RF GPIO.
- Attiva `SubGHz` (udibile su una radio portatile) o le uscite `Debug` (baseband/RF GPIO configurabili, LED, buzzer); le impostazioni vengono salvate in `/ext/apps_data/dcf77`.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/arha/flipper-dcf77)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/dcf77)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
