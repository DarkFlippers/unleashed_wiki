---
title: "Temp sensors reader"
description: "Lettore universale di sensori di temperatura."
pack: base
category: "GPIO"
appid: "unitemp"
lastUpdated: false
original: ["https://github.com/quen0n/unitemp-flipperzero", "https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp"]
---
# Temp sensors reader

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/unitemp.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge base">Pacchetto Base</span>
  <span class="ul-pack-cat-pill">GPIO / Sensors</span>
</div>

Lettore universale di sensori di temperatura.

![Screenshot di Temp sensors reader su Flipper Zero](/pack/screens/unitemp.png)

| | |
|---|---|
| **Pacchetto** | Pacchetto Base |
| **Categoria** | GPIO |
| **Sottocartella** | `Sensors` |
| **Percorso SD** | `/ext/apps/GPIO/Sensors/unitemp.fap` |
| **Autore** | Quenon |
| **Versione** | `2.2` |
| **Catalogo ufficiale** | [Pubblicata dall'autore](https://lab.flipper.net/apps/unitemp) |

## Come usarla

<p class="ul-pack-manual-src">Note d'uso riassunte dalla <a href="https://github.com/quen0n/unitemp-flipperzero" target="_blank" rel="noopener">documentazione originale</a>.</p>

- Collega i sensori a `3V3` (`pin 9`) e `GND` (`8`/`11`/`18`): Single/1-Wire `Data` su GPIO (`pin 17` `1W` preferito); SPI `MOSI` `A7`/`2`, `MISO` `A6`/`3`, `SCK` `B3`/`5`, `CS` GPIO; oppure I2C.
- Apri `Apps → GPIO → Sensors → Temp sensors reader`, scegli `Add a new sensor`, configura `Model`, `Name` e pin o `I2C address`, poi `Save`.
- Leggi in tempo reale temperatura, umidità, pressione, CO2, indice di calore, punto di rugiada e indicatori di qualità ambientale.
- Cambia le unità (`°C`/`°F`, `mmHg`/`inHg`/`kPa`/`hPa`) in `Settings`; i sensori salvati risiedono in `/ext/unitemp/sensors.cfg`.

## Note del pacchetto

DHT11/22, DS18B20, BMP280, HTU21x e altri.

## Come ottenerla

<div class="ul-pack-install-box">

Preinstallata nella build **predefinita** di Unleashed e nella build <span class="ul-build-tag ul-build-e">e</span>. Per installarla separatamente, scarica il pacchetto Base dalle release di [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) e copia l'app sulla scheda SD.

</div>

## Link

- [Repository upstream](https://github.com/quen0n/unitemp-flipperzero)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/unitemp)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
