---
title: "24Cxx Programmer"
description: "Programador de EEPROM 24Cxx por I2C con opciones de lectura, escritura, borrado y volcado/restauración."
pack: extra
category: "GPIO"
appid: "24cxxprog"
lastUpdated: false
original: ["https://github.com/kamylwnb/24cxxprog", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog"]
---
# 24Cxx Programmer

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/24cxxprog.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">GPIO / Programmers</span>
</div>

Programador de EEPROM 24Cxx por I2C con opciones de lectura, escritura, borrado y volcado/restauración.

![Captura de pantalla de 24Cxx Programmer en Flipper Zero](/pack/screens/24cxxprog.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | GPIO |
| **Subcarpeta** | `Programmers` |
| **Ruta en SD** | `/ext/apps/GPIO/Programmers/24cxxprog.fap` |
| **Autor** | @Dr.Mosfet |
| **Versión** | `2.1` |
| **Catálogo oficial** | [Publicado por el autor](https://lab.flipper.net/apps/24cxxprog) |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/kamylwnb/24cxxprog" target="_blank" rel="noopener">documentación original</a>.</p>

- Conecta un chip EEPROM I2C 24Cxx al Flipper en `C0` (`SCL`), `C1` (`SDA`), `3.3V` y `GND`.
- Abre `Apps → GPIO → Programmers → 24Cxx Programmer` para leer (visor hexadecimal desplazable), escribir en direcciones específicas o borrar por byte, página o chip completo.
- Vuelca o restaura copias de seguridad `.bin` y `.rom` en `/ext/24cxxprog` con indicador de progreso en vivo.
- Configura la dirección I2C (`0x50`–`0x57`), tamaño de memoria automático/manual (`1KB`–`64KB`+) y tamaño de página (`8`–`256` bytes); los ajustes se conservan entre sesiones.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/kamylwnb/24cxxprog)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/24cxxprog)
- [Catálogo de Flipper Lab](https://lab.flipper.net/apps/24cxxprog)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
