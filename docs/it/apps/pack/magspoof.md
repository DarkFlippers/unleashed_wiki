---
title: "MagSpoof"
description: "Permette la trasmissione wireless dei dati di bande magnetiche."
pack: extra
category: "GPIO"
appid: "magspoof"
lastUpdated: false
original: ["https://github.com/zacharyweiss/magspoof_flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper"]
---
# MagSpoof

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/magspoof.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO</span>
</div>

Permette la trasmissione wireless dei dati di bande magnetiche.

![Screenshot di MagSpoof su Flipper Zero](/pack/screens/magspoof.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Percorso SD** | `/ext/apps/GPIO/magspoof.fap` |
| **Autore** | Zachary Weiss |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/magspoof) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/zacharyweiss/magspoof_flipper" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega una scheda TX MagSpoof con ponte H/bobina (es. Multi Pass, flipspoof, Electronic Cats Magspoof; emula soltanto, non legge) ai GPIO predefiniti `A7`, `A6`, `A4` (rimappabili) e `5V` (pin 1) se necessario.
- Il primo avvio crea `/ext/apps_data/magspoof/` con modelli `.mag` di esempio (legge anche `/ext/mag` o `/ext/magspoof`); apri `Apps → GPIO → MagSpoof`.
- Configura `Input pin`, `Output pin`, `TX via` (GPIO oppure RFID/NFC/RF/Piezo interni sperimentali), `Clock`, `Track`, `Reverse`, `Repeat` e `Interpacket`, quindi seleziona `Emulate`.
- Posiziona l'angolo della bobina direttamente sopra la testina di lettura e prova leggere variazioni di angolazione o distanza sui lettori schermati.

## Note del pacchetto

Modalità lettura di hummusec + correzioni GPIO e alimentazione.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/zacharyweiss/magspoof_flipper)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/magspoof_flipper)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/magspoof)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
