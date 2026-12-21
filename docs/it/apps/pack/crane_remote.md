---
title: "Telecrane Control"
description: "Invia frame forgiati a radiocomandi per gru 2FSK in stile Telecrane (848,93 / 850,92 MHz)."
pack: extra
category: "Sub-GHz"
appid: "crane_remote"
lastUpdated: false
original: ["https://github.com/nmatt0/telecrane-contol", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote"]
---
# Telecrane Control

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/crane_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Sub-GHz</span>
</div>

Invia frame forgiati a radiocomandi per gru 2FSK in stile Telecrane (848,93 / 850,92 MHz).

![Screenshot di Telecrane Control su Flipper Zero](/pack/screens/crane_remote.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Sub-GHz |
| **Percorso SD** | `/ext/apps/Sub-GHz/crane_remote.fap` |
| **Autore** | nmatt0 |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/nmatt0/telecrane-contol" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → Sub-GHz → Telecrane Control` e scegli `Sniff RC` (salta tra i canali per catturare il seriale di un radiocomando attivo), `New RC from Serial` o `My RCs`.
- Il formato del seriale è `C` + nibble esadecimale del canale (`C0`–`CF`) + 6 cifre decimali per 3 byte di ID (es. `C8123456` = ch8); `ch8` (`848.934 MHz`) e `ch9` (`850.918 MHz`) sono verificati via radio (passi di `1.9843 MHz`).
- In `My RCs` tieni premuto `OK` su un comando (`start`, `stop`, `up`, `down`, `north`, `south`, `east`, `west`, `aux 1-4`) per la trasmissione 2FSK hold-to-talk; al rilascio invia una breve coda idle (tranne `STOP`).
- I radiocomandi salvati risiedono in `/ext/apps_data/crane_remote` insieme ai log per sessione `debug.log`; supporta `5V GPIO` (pin 1) per moduli RF esterni.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/nmatt0/telecrane-contol)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/crane_remote)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
