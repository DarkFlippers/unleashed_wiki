---
title: "VK Thermo"
description: "Lee la temperatura de tu implante VivoKey Thermo o Temptress por NFC. Compatible con sensores TMP112/117/119. Seguimiento multidispositivo, historial y gráficas."
pack: extra
category: "NFC"
appid: "vk_thermo"
lastUpdated: false
original: ["https://github.com/VivoKey/vkthermo-flipper", "https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo"]
---
# VK Thermo

<div class="ul-pack-app-meta">
  <span class="ul-pack-icon-chip"><img src="/pack/icons/vk_thermo.png" alt="" width="10" height="10" /></span>
  <span class="ul-pack-badge extra">Paquete Extra</span>
  <span class="ul-pack-cat-pill">NFC</span>
</div>

Lee la temperatura de tu implante VivoKey Thermo o Temptress por NFC. Compatible con sensores TMP112/117/119. Seguimiento multidispositivo, historial y gráficas.

![Captura de pantalla de VK Thermo en Flipper Zero](/pack/screens/vk_thermo.png)

| | |
|---|---|
| **Paquete** | Paquete Extra |
| **Categoría** | NFC |
| **Ruta en SD** | `/ext/apps/NFC/vk_thermo.fap` |
| **Autor** | VivoKey Technologies |
| **Versión** | `1.1` |
| **Catálogo oficial** | No está en el catálogo oficial |

## Cómo usarla

<p class="ul-pack-manual-src">Instrucciones resumidas de la <a href="https://github.com/VivoKey/vkthermo-flipper" target="_blank" rel="noopener">documentación original</a>.</p>

- Abre `Apps → NFC → VK Thermo` (el escaneo continuo empieza solo) y mantén la antena NFC sobre un implante ISO15693 VivoKey Thermo o Temptress.
- En escaneo: `Left` abre gráfico, `OK` abre registro, `Right` abre ajustes (`Temp Unit:`, `EH Timeout:`, `Vibro/Haptic:`, `Sound:`, `LED FX:`), `Back` sale.
- En registro/gráfico: `Left`/`Right` rotan UIDs seguidos; mantén `OK` en registro para borrar historial o pulsa `OK` en gráfico para alternar el modo de comparación.
- Las lecturas se exportan automáticamente por UID a `/ext/apps_data/vk_thermo/<UID>.csv` (`timestamp,device_type,celsius,fahrenheit,celsius2,fahrenheit2`).

## Notas del paquete

Lee la temperatura de implantes VivoKey Thermo mediante NFC ISO15693.

## Cómo conseguirla

<div class="ul-pack-install-box">

Preinstalada en la compilación <span class="ul-build-tag ul-build-e">e</span> de Unleashed. Para añadirla a una compilación **estándar** o <span class="ul-build-tag ul-build-c">c</span>, descarga el paquete Extra desde los lanzamientos de [xMasterX/all-the-plugins](https://github.com/xMasterX/all-the-plugins/releases/latest) y copia la aplicación a tu tarjeta SD.

</div>

## Enlaces

- [Repositorio original](https://github.com/VivoKey/vkthermo-flipper)
- [Código del paquete (all-the-plugins)](https://github.com/xMasterX/all-the-plugins/tree/dev/non_catalog_apps/vk_thermo)
- [← Todas las aplicaciones del paquete](/es/apps/pack/)
