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

- Apri `Apps → Tools → Clocks → DCF77 Transmitter`, scegli un segnale orario (`DCF77`, `WWVB`, `MSF`, `JJY`, `BPC`, `BSF` o `HBG`) in `Signal & LF` e premi `Start`.
- Usa `Advanced` per configurare `Time warp` (pausa, inversione o velocità del tempo), `Tx Ratio` o una frequenza LF personalizzata (`20–200 kHz`).
- Attiva le uscite `SubGHz` o `Debug` (GPIO banda base/RF configurabile, LED, buzzer); le impostazioni si salvano in `/ext/apps_data/dcf77`.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/arha/flipper-dcf77)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/flipper-dcf77)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/dcf77)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
