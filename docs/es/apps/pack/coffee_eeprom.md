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

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/coffee_eeprom.fap` |
| **Autor** | wh00hw |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

- Conecta el chip EEPROM de la cafetera objetivo a los pines I2C del Flipper (`C0` SCL / `C1` SDA).
- Abre `Apps → GPIO → Programmers → Coffee EEPROM` para leer, modificar y escribir el contenido del chip.
- Los volcados `.bin` de la EEPROM se guardan en `/ext/apps_data/coffee_eeprom/Dump`.

## Cómo conseguirla

Preinstalada en la compilación e de Unleashed. Para añadirla a una compilación estándar o c, descarga el paquete Extra desde los lanzamientos de xMasterX/all-the-plugins y copia la aplicación a tu tarjeta SD.

## Enlaces

- [Repositorio original](https://github.com/wh00hw/Coffee-EEPROM-FAP)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/coffee_eeprom)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
