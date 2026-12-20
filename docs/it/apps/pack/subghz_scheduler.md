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

- Apri `Apps → Sub-GHz → Sub-GHz Scheduler` e scegli `New Schedule` (o `Load Schedule` per i file `.sch` in `/ext/subghz_scheduler`).
- Seleziona un file `.sub` o una playlist `.txt` e imposta l'intervallo `H:M:S` (`Left`/`Right` per il campo, `Up`/`Down` per il valore, `OK` per salvare).
- Configura temporizzazione (`Relative`/`Precise`), modalità (`Normal`/`Immediate`/`One-Shot`), numero di TX (`x1`–`x6`) e ritardo prima di avviare.

## Note del pacchetto

Riscritta da @xMasterX per funzionare con tutti i tipi di chiavi.

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/shalebridge/flipper-subghz-scheduler)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subghz-scheduler)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/subghz_scheduler)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
