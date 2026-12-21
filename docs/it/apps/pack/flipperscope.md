---
title: "Scope"
description: "Applicazione oscilloscopio: applica il segnale al pin 16/PC0 con tensione da 0 V a 2,5 V e la massa al pin 18/GND."
pack: extra
category: "GPIO"
appid: "flipperscope"
lastUpdated: false
original: ["https://github.com/anfractuosity/flipperscope", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope"]
---
# Scope

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/flipperscope.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Applicazione oscilloscopio: applica il segnale al pin 16/PC0 con tensione da 0 V a 2,5 V e la massa al pin 18/GND.

![Screenshot di Scope su Flipper Zero](/pack/screens/flipperscope.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/flipperscope.fap` |
| **Autore** | anfractuosity |
| **Versione** | `0.4` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/flipperscope) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/anfractuosity/flipperscope" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega il segnale in ingresso (`0V` fino a `2.5V` max) al pin 16 (`PC0`) e la massa al pin 18 (`GND`).
- Apri `Apps → GPIO → Testers → Scope`, configura `Time period`, `Scale`, `FFT window` e `Measurement` in `Setup`, poi seleziona `Run`.
- Premi `OK` per mettere in pausa o riprendere la traccia live; misura frequenza (Hz), tensione min/max/`Vpp` ed esegue l'analisi spettrale FFT.
- Le catture `.dat` salvate contengono campioni ADC grezzi unsigned a 16 bit little-endian (`<H`), convertibili con `(raw / 2500) * 2.5 V`.

## Note del pacchetto

Corretti problemi furi_bus da @xMasterX.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/anfractuosity/flipperscope)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/flipperscope)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/flipperscope)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
