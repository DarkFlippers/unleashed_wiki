---
title: "Fake Chip Detector"
description: "Verifica se un sensore I2C è davvero il chip dichiarato prima di saldarlo."
pack: extra
category: "GPIO"
appid: "fake_chip_detector"
lastUpdated: false
original: ["https://github.com/hleserg/flipper-fake-chip-detector", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector"]
---
# Fake Chip Detector

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/fake_chip_detector.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Verifica se un sensore I2C è davvero il chip dichiarato prima di saldarlo.

![Screenshot di Fake Chip Detector su Flipper Zero](/pack/screens/fake_chip_detector.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Programmers` |
| **Percorso SD** | `/ext/apps/GPIO/Programmers/fake_chip_detector.fap` |
| **Autore** | hleserg |
| **Versione** | `0.13` |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/hleserg/flipper-fake-chip-detector" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega il sensore I2C (solo `3.3V`, massa per prima): pin 8 → `GND`, pin 9 → `3V3`, pin 15 → `SDA`, pin 16 → `SCL`; `How to wire` mostra i collegamenti in tempo reale e rileva pull-up `SDA` su pin errati.
- Apri `Apps → GPIO → Programmers → Fake Chip Detector` ed esegui `Scan I2C bus` o `Scan 1-Wire` per identificare 82 componenti supportati tramite ID di registro e funzione (es. BMP280 vs BME280, MPU6500 vs MPU9250).
- Avvia `Live tests` (inclusi test personalizzati da scheda SD) per verificare il reale funzionamento del sensore e generare un report di verifica su schermo.
- Usa `UART self-test` e `Settings` per configurare velocità di scansione, notifiche e salvataggio automatico dei log.

## Note del pacchetto

Legge il registro ID di fabbrica di un sensore I2C per verificare se corrisponde realmente al chip dichiarato.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/hleserg/flipper-fake-chip-detector)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
