---
title: "DCF77 Clock Spoof"
description: "Simula un segnale orario DCF77 con orario selezionabile sull'antenna RFID e sul pin GPIO A4."
pack: extra
category: "Tools"
appid: "dcf77_clock_spoof"
lastUpdated: false
original: ["https://github.com/molodos/dcf77-clock-spoof", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof"]
---
# DCF77 Clock Spoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/dcf77_clock_spoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Strumenti / Clocks</span>
</div>

Simula un segnale orario DCF77 con orario selezionabile sull'antenna RFID e sul pin GPIO A4.

![Screenshot di DCF77 Clock Spoof su Flipper Zero](/pack/screens/dcf77_clock_spoof.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Strumenti |
| **Sottocartella** | `Clocks` |
| **Percorso SD** | `/ext/apps/Tools/Clocks/dcf77_clock_spoof.fap` |
| **Autore** | mdaskalov & Molodos |
| **Versione** | `1.1` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/dcf77_clock_spoof) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/molodos/dcf77-clock-spoof" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Tools → Clocks → DCF77 Clock Spoof`; posiziona un orologio DCF77 entro `50 cm` dall'antenna RFID (sincronizza in 2–5 min), oppure usa il segnale PWM a `77.5 kHz` su GPIO `A4` (pin 4).
- Controlli predefiniti: `OK` attiva/disattiva il lampeggio LED, `Up`/`Down` alterna tra `CEST` (ora legale) e `CET` e `Left`/`Right` entra in modalità modifica.
- Controlli in modifica: `Left`/`Right` seleziona ore/minuti/secondi, `Up`/`Down` regola il valore (aggiorna la data in overflow), `OK` salva e `Back` annulla.
- Per l'uscita GPIO `A4`, collega un'antenna in ferrite tramite una resistenza da `330 Ω` e un condensatore verso `GND` (o un piccolo cicalino/auricolare); mantieni una portata ridotta per test locali.

## Note del pacchetto

fork di dcf77-clock-sync.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/molodos/dcf77-clock-spoof)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/dcf77_clock_spoof)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/dcf77_clock_spoof)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
