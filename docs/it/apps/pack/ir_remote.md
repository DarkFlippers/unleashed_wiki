---
title: "IR Remote"
description: "Associa qualsiasi tasto di un telecomando IR ai pulsanti del D-pad di Flipper Zero, offrendo un modo alternativo per usarlo come telecomando IR."
pack: extra
category: "Infrared"
appid: "ir_remote"
lastUpdated: false
original: ["https://github.com/Hong5489/ir_remote", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote"]
---
# IR Remote

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/ir_remote.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">Infrarossi</span>
</div>

Associa qualsiasi tasto di un telecomando IR ai pulsanti del D-pad di Flipper Zero, offrendo un modo alternativo per usarlo come telecomando IR.

![Screenshot di IR Remote su Flipper Zero](/pack/screens/ir_remote.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | Infrarossi |
| **Percorso SD** | `/ext/apps/Infrared/ir_remote.fap` |
| **Autore** | @Hong5489 & @friebel & @d4ve10 |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Hong5489/ir_remote" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Salva i file di mappatura `.txt` in `/ext/infrared/remote` (o `/ext/ir_remote`): `REMOTE: /ext/infrared/<file>.ir` con nomi segnale per pressione breve (`UP`/`DOWN`/`LEFT`/`RIGHT`/`OK`/`BACK`) e prolungata (`UPHOLD`..`OKHOLD`).
- Aggiungi `REPEATSIGNAL: false` per disattivare la ripetizione a pressione prolungata, separa fino a 11 telecomandi nello stesso file con righe vuote e scegli opzionalmente IR interno o esterno (`5V` pin 1 supportato).
- Apri `Apps → Infrared → IR Remote`, seleziona un file `.txt`, premi o tieni premuti i tasti per trasmettere e tieni premuto `Back` per uscire.

## Note del pacchetto

miglioramenti di friebel: opzione Hold e supporto RAW di d4ve10.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Hong5489/ir_remote)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/ir_remote)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
