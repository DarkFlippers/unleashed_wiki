---
title: "Sub-GHz Bruteforcer"
description: "Sub-GHz BruteForcer del firmware Unleashed."
pack: base
category: "Sub-GHz"
appid: "subghz_bruteforcer"
lastUpdated: false
original: ["https://github.com/derskythe/flipperzero-subbrute", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute"]
---
# Sub-GHz Bruteforcer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/subghz_bruteforcer.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Sub-GHz BruteForcer del firmware Unleashed.

![Screenshot di Sub-GHz Bruteforcer su Flipper Zero](/pack/screens/subghz_bruteforcer.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/subghz_bruteforcer.fap` |
| **Autore** | @derskythe & xMasterX |
| **Versione** | `4.3` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/derskythe/flipperzero-subbrute" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Sub-GHz Bruteforcer`, scegli protocollo/frequenza con `Up`/`Down` (predefinito `CAME 12bit 433MHz`, oppure `BF existing dump` in fondo per iterare 1–2 byte di un tuo file `.sub`), regola le ripetizioni per protocollo con `Left`/`Right` e premi `OK`.
- Nella schermata di attacco (in pausa): `OK` avvia/ferma, `Left`/`Right` avanza di `-1`/`+1` (tieni premuto per `-50`/`+50`), `Down` ritrasmette il codice corrente, una pressione breve di `Up` (`Save`) salva un file `.sub` in `/ext/subghz` e **tenere premuto `Up`** apre il menu **Extra Settings**.
- In **Extra Settings** (tieni premuto `Up` in pausa), modifica i valori con `Left`/`Right` e premi `OK` su `Show Extra` per mostrare tutte le opzioni per protocollo (salvate automaticamente con `Back` in `/ext/apps_data/subghz_bruteforcer/bruteforcer.settings`):
- `TimeDelay` (`0`–`255` ms, predefinito `6`): pausa tra i codici trasmessi (più breve è più veloce, più lunga aiuta i ricevitori lenti); `Repeats` (`1`–`100`): trasmissioni per codice (sincronizzato con `Left`/`Right` nell'elenco principale).
- `Te` (`100`–`600` µs, mostrato sui protocolli con `TE` come Holtek HT12X, UNILARM, SMC5326, PT2260, PT2262 o sui file `.sub` caricati con `TE`): sovrascrive la durata base dell'impulso per oscillatori con deriva; `PT2262Code` (solo PT2262: `0001`, `0010`, `0100`, `1000`, `1100`, `0F00`, `00F0`, `F000`, `1001`): seleziona il codice pulsante/apertura aggiunto dopo gli 8 dip switch.

## Note del pacchetto

originale di Ganapati & xMasterX.

## Guida dettagliata

- [Leggi la guida wiki completa per questa app](/it/subghz/bruteforce)

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/derskythe/flipperzero-subbrute)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/subbrute)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
