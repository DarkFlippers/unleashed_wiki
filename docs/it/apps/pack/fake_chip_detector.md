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

- Collega il sensore I2C (prima la massa, solo 3.3V): pin 8 → GND, pin 9 → 3V3, pin 15 → SDA, pin 16 → SCL.
- Apri `Apps → GPIO → Programmers → Fake Chip Detector` e seleziona `Scan I2C bus` o `Scan 1-Wire` (vedi `How to wire` come guida).
- Usa `Live tests`, `UART self-test` e `Settings` per configurare velocità di scansione, notifiche e salvataggio automatico dei log.

## Note del pacchetto

Legge il registro ID di fabbrica di un sensore I2C per verificare se corrisponde realmente al chip dichiarato.

## Come ottenerla

Preinstallata nella build e di Unleashed. Per aggiungerla a una build predefinita o c, scarica il pacchetto Extra dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/hleserg/flipper-fake-chip-detector)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/fake_chip_detector)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
