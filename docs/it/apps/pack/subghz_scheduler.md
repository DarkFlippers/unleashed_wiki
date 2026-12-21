---
title: "Sub-GHz Scheduler"
description: "Invia un segnale Sub-GHz singolo o ripetuto a un intervallo prestabilito."
pack: base
category: "Sub-GHz"
appid: "subghz_scheduler"
lastUpdated: false
original: ["https://github.com/shalebridge/flipper-subghz-scheduler", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler"]
---
# Sub-GHz Scheduler

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_scheduler.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Invia un segnale Sub-GHz singolo o ripetuto a un intervallo prestabilito.

![Screenshot di Sub-GHz Scheduler su Flipper Zero](/pack/screens/subghz_scheduler.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/subghz_scheduler.fap` |
| **Autore** | Patrick Edwards |
| **Versione** | `3.5` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/subghz_scheduler) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/shalebridge/flipper-subghz-scheduler" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Sub-GHz Scheduler` e scegli `New Schedule` o `Load Schedule` (file `.sch` in `/ext/subghz_scheduler`).
- Scegli un file `.sub` o una playlist `.txt` e imposta `H:M:S` (`00:00:01`–`99:59:59`): `Left`/`Right` seleziona il campo, `Up`/`Down` cambia il valore, `OK` salva, `Back` annulla.
- Imposta temporizzazione (`Relative` da fine a inizio o `Precise` da inizio a inizio), modalità (`Normal`/`Immediate`/`One-Shot`), conteggio TX (`x1`–`x6`), ritardo (`0–1000 ms`, passi `50 ms`) e radio.
- Per playlist `.txt`, imposta `Step` su `All` o `One` con pianificazione `Uniform`, `Per Line` (`00:00:00` raggruppa le righe) o giornaliera `Time` (`HH:MM:SS`).

## Note del pacchetto

Riscritta da @xMasterX per funzionare con tutti i tipi di chiavi.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/subghz_scheduler)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
