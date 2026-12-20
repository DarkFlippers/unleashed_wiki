---
title: "[YRM100] UHF RFID"
description: "Sfrutta il modulo YRM100 per abilitare le funzionalità RFID UHF."
pack: extra
category: "GPIO"
appid: "uhf_rfid"
lastUpdated: false
original: ["https://github.com/frux-c/uhf_rfid", "https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid"]
---
# [YRM100] UHF RFID

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/uhf_rfid.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / UHF</span>
</div>

Sfrutta il modulo YRM100 per abilitare le funzionalità RFID UHF.

![Screenshot di [YRM100] UHF RFID su Flipper Zero](/pack/screens/uhf_rfid.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `UHF` |
| **Percorso SD** | `/ext/apps/GPIO/UHF/uhf_rfid.fap` |
| **Autore** | @frux-c |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | [Pubblicata da UFW](https://lab.flipper.net/apps/uhf_rfid) |

## Come usarla

- Collega un modulo UHF RFID YRM100 alla UART di Flipper (`TX` 13 / `RX` 14), 5V (pin 1) e `A7` (pin 2).
- Apri `Apps → GPIO → UHF → [YRM100] UHF RFID` e scegli `Read Tag` o `Saved` per ispezionare i banchi EPC, TID e USER.
- Usa `Write` (`Write EPC`, `Write User`, ecc.) e regola `Baudrate`, `Power(DBM)` e `Region` nelle impostazioni del modulo.

## Note del pacchetto

In sviluppo (WIP) -> (+ aggiunta icona da @xMasterX).

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/frux-c/uhf_rfid)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/apps_source_code/uhf_rfid)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/uhf_rfid)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
