---
title: "Volt Probe"
description: "Voltmetro, tester fusibili e sonda di alimentazione per i GPIO di Flipper Zero. ADC 0–2,048 V diretto, x6/x11 con partitore esterno. Il test fusibili rileva solo la presenza di tensione, non gli ohm. Testato su hardware reale."
pack: extra
category: "GPIO"
appid: "volt_probe"
lastUpdated: false
original: ["https://github.com/Leeak82/Volt-Probe", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe"]
---
# Volt Probe

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/volt_probe.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Testers</span>
</div>

Voltmetro, tester fusibili e sonda di alimentazione per i GPIO di Flipper Zero. ADC 0–2,048 V diretto, x6/x11 con partitore esterno. Il test fusibili rileva solo la presenza di tensione, non gli ohm. Testato su hardware reale.

![Screenshot di Volt Probe su Flipper Zero](/pack/screens/volt_probe.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Testers` |
| **Percorso SD** | `/ext/apps/GPIO/Testers/volt_probe.fap` |
| **Autore** | Anthony Lee |
| **Versione** | `1.0` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/Leeak82/Volt-Probe" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Apri `Apps → GPIO → Testers → Volt Probe` e leggi prima `Wiring & Safety`; verifica su una sorgente nota (es. pila AA da 1.5 V su `x1` `PA7`) prima dell'uso su veicoli.
- In `Voltmeter` usa `Up`/`Down` per scegliere il pin di misura (`PA7`/`2`, `PA6`/`3`, `PA4`/`4`, `PC3`/`7`, `PC1`/`15`, `PC0`/`16`), `Left`/`Right` per la portata e `OK` per bloccare la lettura.
- Portate: `x1` diretta (`0`–`2.048 V`, non superare mai `3.3 V` su un pin), `x6` (partitore `10k`+`2k`, ~`12.29 V`), `x11` (`10k`+`1k`, ~`22.53 V`).
- Per `Fuse Tester` (alimentazione SPENTA, fusibile isolato), collega `3V3` (`pin 9`) → `1k` → fusibile → `PA7` (`pin 2`) con pulldown `10k` verso `GND` (controllo tensione, non ohm).
- Usa `Power Probe` solo per uscite a bassa corrente `5V`/`3.3V`/`PB2` (i pin 3.3V reggono max 20 mA; non pilotano motori o lampade).

## Note del pacchetto

Voltmetro GPIO (0–2,048 V diretto, partitore x6/x11), tester fusibili e sonda di alimentazione 5V/3,3V/PB2 + correzioni uscita, ADC/GPIO e UI.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/Leeak82/Volt-Probe)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/volt_probe)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
