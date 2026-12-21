---
title: "Coffee EEPROM"
description: "Lee y edita chips de memoria EEPROM de cafeteras y máquinas de espresso compatibles por GPIO."
pack: extra
category: "GPIO"
appid: "coffee_eeprom"
lastUpdated: false
original: ["https://github.com/wh00hw/Coffee-EEPROM-FAP", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom"]
---
# Coffee EEPROM

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/coffee_eeprom.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Lee y edita chips de memoria EEPROM de cafeteras y máquinas de espresso compatibles por GPIO.

![Captura de pantalla de Coffee EEPROM en Flipper Zero](/pack/screens/coffee_eeprom.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Autor** | wh00hw |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/wh00hw/Coffee-EEPROM-FAP" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta la EEPROM de la cafetera al GPIO del Flipper: `SDA` → pin 15 (`C1`), `SCL` → pin 16 (`C0`), `VCC` (`3.3V`) → pin 9, `GND` → pin 18, con dos resistencias pull-up de `4.7kΩ` (`SDA`→`VCC` y `SCL`→`VCC`).
- Abre `Apps → GPIO → Programmers → Coffee EEPROM` para leer el saldo de crédito actual al iniciar.
- Controles: pulsa `Left` para cargar un volcado `.bin` desde almacenamiento, `Right` para volcar la EEPROM `.bin` a `/ext/apps_data/coffee_eeprom/Dump` y mantén `OK` para entrar al editor de crédito.
- En el editor de crédito, usa `Left`/`Right` para mover el cursor de dígito y `Up`/`Down` para fijar el valor (`0.01` a `655.35`).

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
