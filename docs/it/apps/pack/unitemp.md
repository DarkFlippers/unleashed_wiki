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

- Collega un sensore digitale supportato (DHT11/22, DS18B20, BMP280, HTU21x, ecc.) via I2C, SPI, 1-Wire o un pin GPIO configurabile.
- Apri `Apps → GPIO → Sensors → Temp sensors reader`, seleziona `Add a new sensor`, imposta `Model`, `Name` e pin o `I2C address`, quindi `Save`.
- Cambia le unità di temperatura e pressione in `Settings`; le definizioni dei sensori vengono salvate in `/ext/unitemp/sensors.cfg`.

## Note del pacchetto

DHT11/22, DS18B20, BMP280, HTU21x e altri.

## Come ottenerla

Preinstallata nella build predefinita di Unleashed e nella build e. Per installarla separatamente, scarica il pacchetto Base dalle release di xMasterX/all-the-plugins e copia l'app sulla scheda SD.

## Link

- [Repository upstream](https://github.com/quen0n/unitemp-flipperzero)
- [Sorgente del pacchetto (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/base_pack/uni_temp)
- [Catalogo Flipper Lab](https://lab.flipper.net/apps/unitemp)
- [← Tutte le app dei pacchetti](/it/apps/pack/)
