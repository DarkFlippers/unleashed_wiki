---
title: "[BME280] Vario"
description: "Variometro per parapendio ed escursionismo con sensore di pressione BME280."
pack: extra
category: "GPIO"
appid: "vario"
lastUpdated: false
original: ["https://github.com/xumbax/flipper-vario", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario"]
---
# [BME280] Vario

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vario.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Pacchetto Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Variometro per parapendio ed escursionismo con sensore di pressione BME280.

![Screenshot di [BME280] Vario su Flipper Zero](/pack/screens/vario.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Extra |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/vario.fap` |
| **Autore** | xumbax |
| **Catalogo ufficiale** | Non presente nel catalogo ufficiale |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/xumbax/flipper-vario" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega un BME280 o BMP280 via I2C (rilevamento automatico `0x76`/`0x77`): `pin 9` (`3.3V`)→`VCC`, `pin 11`→`GND`, `pin 16` (`C0`)→`SCL`, `pin 15` (`C1`)→`SDA`.
- Apri `Apps → GPIO → Sensors → [BME280] Vario` per vedere altitudine, velocità verticale filtrata Kalman (barra `±5 m/s` e grafico ~228 s), temperatura e pressione.
- Nella schermata principale premi `Up` per attivare/disattivare l'audio (`M` = muto), `Down` per la retroilluminazione fissa, `OK` per il menu e `Back` per uscire.
- Usa `Correct Alt.` dal menu (`Up`/`Down` ±10 m, `OK` per applicare); `/ext/VarioLog.csv` registra ogni 30 s e si azzera a ogni avvio.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build <span class="ul-build-tag ul-build-e">e</span> di Unleashed. Per aggiungerla a una build **predefinita** o <span class="ul-build-tag ul-build-c">c</span>, scarica il pacchetto Extra dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/xumbax/flipper-vario)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vario)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
